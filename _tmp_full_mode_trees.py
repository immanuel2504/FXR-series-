"""Dump FULL property trees for PUT /cloud/mode — improved items expansion."""
from __future__ import annotations

import json
from pathlib import Path

import yaml

ROOT = Path(r"c:\Users\Admin\Desktop\FXR-Series")
OUT_FXR = ROOT / "api_field_details" / "PUT_cloud_mode_FXR_tree.md"
OUT_FX = ROOT / "api_field_details" / "PUT_cloud_mode_FX9600_tree.md"
OUT_COMBINED = ROOT / "api_field_details" / "PUT_cloud_mode.md"


def resolve(doc, ref: str):
    node = doc
    for p in ref[2:].split("/"):
        p = p.replace("~1", "/").replace("~0", "~")
        node = node[p]
    return node


def deref(schema, doc, stack=None):
    stack = list(stack or [])
    while isinstance(schema, dict) and "$ref" in schema:
        ref = schema["$ref"]
        if not ref.startswith("#/"):
            return {"type": "external-ref", "description": ref}
        if ref in stack:
            return {"type": "circular-ref", "description": ref}
        stack.append(ref)
        schema = resolve(doc, ref)
    return schema if isinstance(schema, dict) else {}


def type_label(schema, doc):
    schema = deref(schema, doc)
    parts = []
    t = schema.get("type")
    if isinstance(t, list):
        parts.append("|".join(str(x) for x in t))
    elif t:
        parts.append(str(t))
    if schema.get("enum") is not None:
        ev = schema["enum"]
        if isinstance(ev, list) and len(ev) <= 16:
            parts.append("enum=" + "|".join(str(x) for x in ev))
        else:
            parts.append("enum")
    for k in ("oneOf", "anyOf", "allOf"):
        if k in schema:
            parts.append(k)
    if "items" in schema and "array" not in parts:
        parts.append("array?")
    if not parts:
        if "properties" in schema or "patternProperties" in schema:
            parts.append("object")
        elif "items" in schema:
            parts.append("array")
        else:
            parts.append("?")
    return ",".join(parts)


def iter_branches(schema, doc, stack=None):
    schema = deref(schema, doc, stack)
    if not isinstance(schema, dict):
        return
    for k, v in (schema.get("properties") or {}).items():
        yield k, v
    for pat, v in (schema.get("patternProperties") or {}).items():
        yield f"<{pat}>", v
    add = schema.get("additionalProperties")
    if isinstance(add, dict):
        yield "<*>", add
    if "items" in schema:
        yield "[]", schema["items"]
    for sub in schema.get("allOf") or []:
        for k, v in iter_branches(sub, doc, stack):
            yield k, v
    for key in ("oneOf", "anyOf"):
        for i, sub in enumerate(schema.get(key) or []):
            yield f"[{key}#{i}]", sub


def tree_lines(schema, doc, name="body", prefix="", is_last=True, depth=0, max_depth=22, stack=None, seen_local=None):
    lines = []
    stack = list(stack or [])
    seen_local = set(seen_local or [])
    connector = "`- " if is_last else "|- "
    schema_d = deref(schema, doc, stack)
    lines.append(f"{prefix}{connector}{name}: {type_label(schema_d, doc)}")
    if depth >= max_depth:
        lines.append(f"{prefix}{'   ' if is_last else '|  '}... (max depth)")
        return lines
    child_prefix = prefix + ("   " if is_last else "|  ")
    sid = id(schema_d)
    if sid in seen_local and depth > 0:
        lines.append(f"{child_prefix}`- (already expanded)")
        return lines
    seen_local = set(seen_local)
    seen_local.add(sid)
    children = list(iter_branches(schema, doc, stack))
    out_children = []
    seen_keys = set()
    for k, v in children:
        if k.startswith("["):
            out_children.append((k, v))
        elif k not in seen_keys:
            seen_keys.add(k)
            out_children.append((k, v))
    for i, (k, v) in enumerate(out_children):
        last = i == len(out_children) - 1
        lines.extend(tree_lines(v, doc, k, child_prefix, last, depth + 1, max_depth, stack, seen_local))
    return lines


def main():
    fxr = yaml.safe_load((ROOT / "FXR90-rest-api.yaml").read_text(encoding="utf-8"))
    rb = fxr["paths"]["/cloud/mode"]["put"]["requestBody"]["content"]["application/json"]["schema"]
    fxr_sch = resolve(fxr, rb["$ref"])

    fx = json.loads((ROOT / "openapi (2).json").read_text(encoding="utf-8"))
    srb = fx["paths"]["/cloud/mode"]["put"]["requestBody"]["content"]["application/json"]["schema"]
    fx_sch = resolve(fx, srb["$ref"])

    fxr_lines = tree_lines(fxr_sch, fxr, "body")
    fx_lines = tree_lines(fx_sch, fx, "body")

    OUT_FXR.write_text(
        "# PUT /cloud/mode REQUEST — FXR 60/90 (full tree)\n\n```text\n" + "\n".join(fxr_lines) + "\n```\n",
        encoding="utf-8",
    )
    OUT_FX.write_text(
        "# PUT /cloud/mode REQUEST — FX9600 (full tree)\n\n```text\n" + "\n".join(fx_lines) + "\n```\n",
        encoding="utf-8",
    )
    OUT_COMBINED.write_text(
        "# PUT /cloud/mode — full schema trees\n\n"
        "**Side:** REQUEST  \n**Status:** PARTIAL\n\n"
        "Full trees (open these — all children expanded):\n\n"
        "- [FXR 60/90 full tree](PUT_cloud_mode_FXR_tree.md)\n"
        "- [FX9600 full tree](PUT_cloud_mode_FX9600_tree.md)\n\n"
        "All `$ref`s resolved; `oneOf`/`anyOf` kept as `[oneOf#N]` / `[anyOf#N]` so no branch is dropped.\n",
        encoding="utf-8",
    )
    print("FXR", len(fxr_lines), "FX9600", len(fx_lines))


if __name__ == "__main__":
    main()
