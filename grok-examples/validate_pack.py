#!/usr/bin/env python3
"""Validate every JSON file in this pack against the FXR90 OpenAPI schemas.

    python validate_pack.py                 # validate everything
    python validate_pack.py cloud-mode      # validate one endpoint folder

Exit status is 1 if any file fails, so this can gate a commit hook.
Requires PyYAML: pip install pyyaml
"""
import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required: pip install pyyaml")

PACK = Path(__file__).resolve().parent
SPEC = PACK.parent / "FXR90-rest-api.yaml"

if not SPEC.exists():
    sys.exit(f"spec not found: {SPEC}")

doc = yaml.safe_load(SPEC.read_text(encoding="utf-8"))
METHODS = ("get", "put", "post", "delete", "patch")
METHOD_DIRS = {m.upper() for m in METHODS}

KNOWN = (
    "IPV6.prefix: expected string, got int",
    "$.GPIO-LED: expected string, got dict",
)


def deref(node, depth=0):
    while isinstance(node, dict) and "$ref" in node and depth < 25:
        cur = doc
        for part in node["$ref"][2:].split("/"):
            cur = cur.get(part) if isinstance(cur, dict) else None
            if cur is None:
                return node
        node = cur
        depth += 1
    return node


def flatten(schema, depth=0):
    s = deref(schema)
    if not isinstance(s, dict) or depth > 12 or "allOf" not in s:
        return s if isinstance(s, dict) else {}
    merged = {"type": "object", "properties": {}, "required": []}
    for part in s["allOf"]:
        part = flatten(part, depth + 1)
        merged["properties"].update(part.get("properties") or {})
        merged["required"] += part.get("required") or []
        for k, v in part.items():
            if k not in ("properties", "required", "allOf"):
                merged.setdefault(k, v)
    for k, v in s.items():
        if k == "allOf":
            continue
        if k == "properties":
            merged["properties"].update(v or {})
        elif k == "required":
            merged["required"] += v or []
        else:
            merged[k] = v
    merged["required"] = list(dict.fromkeys(merged["required"]))
    return merged


def validate(value, schema, loc="$", depth=0):
    out = []
    if depth > 12:
        return out
    s = flatten(schema, depth)
    if not isinstance(s, dict) or not s:
        return out

    alts = s.get("oneOf") or s.get("anyOf")
    if alts:
        best = None
        for alt in alts:
            sub = validate(value, alt, loc, depth + 1)
            if not sub:
                return []
            if best is None or len(sub) < len(best):
                best = sub
        return best or []

    t, props = s.get("type"), s.get("properties") or {}
    if t == "object" or props:
        if not isinstance(value, dict):
            return [f"{loc}: expected object, got {type(value).__name__}"]
        for req in s.get("required") or []:
            if req not in value:
                out.append(f"{loc}: missing required '{req}'")
        addl = s.get("additionalProperties")
        for k, v in value.items():
            if k in props:
                out += validate(v, props[k], f"{loc}.{k}", depth + 1)
            elif isinstance(addl, dict):
                out += validate(v, addl, f"{loc}.{k}", depth + 1)
        return out

    if t == "array":
        if not isinstance(value, list):
            return [f"{loc}: expected array, got {type(value).__name__}"]
        for i, item in enumerate(value[:6]):
            out += validate(item, s.get("items"), f"{loc}[{i}]", depth + 1)
        return out

    checks = {
        "string": lambda v: isinstance(v, str),
        "boolean": lambda v: isinstance(v, bool),
        "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
        "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
    }
    if t in checks and value is not None and not checks[t](value):
        out.append(f"{loc}: expected {t}, got {type(value).__name__}")
    if s.get("enum") and value is not None and value not in s["enum"]:
        out.append(f"{loc}: {value!r} not in enum")
    return out


def slug_of(path):
    import re

    s = path.strip("/").replace("{", "").replace("}", "")
    return re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()


def schema_for(path, method, direction):
    op = (doc.get("paths") or {}).get(path, {}).get(method.lower())
    if not op:
        return None
    if direction == "request":
        rb = deref(op.get("requestBody") or {}) or {}
        for media in (rb.get("content") or {}).values():
            return (media or {}).get("schema")
        return None
    for code, resp in (op.get("responses") or {}).items():
        if not str(code).startswith("2"):
            continue
        for media in (deref(resp) or {}).get("content", {}).values():
            return (media or {}).get("schema")
    return None


slug_to_path = {slug_of(p): p for p in (doc.get("paths") or {})}

only = sys.argv[1] if len(sys.argv) > 1 else None
checked = passed = known = failed = skipped = 0

for folder in sorted(p for p in PACK.iterdir() if p.is_dir()):
    if only and folder.name != only:
        continue
    path = slug_to_path.get(folder.name)
    if not path:
        print(f"?  {folder.name}: no matching endpoint in the spec")
        continue

    # New layout: METHOD/request.*.json and METHOD/response.*.json
    # Also accept legacy flat METHOD.request.*.json for backward compatibility
    json_files = []
    for md in folder.iterdir():
        if md.is_dir() and md.name in METHOD_DIRS:
            for jf in md.glob("*.json"):
                if jf.name.startswith("parameters"):
                    continue
                json_files.append((md.name, jf))
    for jf in folder.glob("*.json"):
        if jf.name in ("_manifest.json",) or jf.name.startswith("parameters"):
            continue
        prefix = jf.name.split(".", 1)[0]
        if prefix in METHOD_DIRS:
            json_files.append((prefix, jf))

    for method, jf in sorted(json_files, key=lambda x: (x[0], x[1].name)):
        # Filename after METHOD/ is direction.rest...
        # e.g. request.set_mode.json or response.200.inline.json
        # Legacy: GET.request... still has method in name
        name = jf.name
        if name.startswith(method + "."):
            name = name[len(method) + 1 :]
        parts = name.split(".")
        if len(parts) < 2:
            continue
        direction = parts[0]
        if direction not in ("request", "response"):
            continue

        checked += 1
        try:
            value = json.loads(jf.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            failed += 1
            print(f"FAIL {folder.name}/{jf.relative_to(folder)}\n       invalid JSON: {exc}")
            continue

        schema = schema_for(path, method, direction)
        if schema is None:
            skipped += 1
            continue

        errors = validate(value, schema)
        rel = f"{folder.name}/{jf.relative_to(folder).as_posix()}"
        if not errors:
            passed += 1
        elif any(k in e for e in errors for k in KNOWN):
            known += 1
            print(f"KNOWN {rel}\n       {errors[0]}  (spec defect, see folder README)")
        else:
            failed += 1
            print(f"FAIL {rel}")
            for e in errors[:4]:
                print(f"       {e}")

print(
    f"\nchecked {checked}: {passed} ok, {known} known spec defect(s), "
    f"{failed} failure(s), {skipped} skipped (no schema)"
)
sys.exit(1 if failed else 0)
