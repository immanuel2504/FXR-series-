import re
from pathlib import Path

text = Path(r"c:\Users\Admin\Desktop\FXR-Series\FXR90-rest-api.yaml").read_text(encoding="utf-8")
parts = re.split(r"(?=^  /cloud/)", text, flags=re.M)
ops = []
for part in parts[1:]:
    path = re.match(r"^  (/cloud/[^\n:]+)", part).group(1)
    for m in re.finditer(r"^    (get|put|post|delete):\n", part, re.M):
        method = m.group(1)
        start = m.start()
        nxt = re.search(r"^    (get|put|post|delete):\n", part[m.end() :], re.M)
        end = m.end() + nxt.start() if nxt else len(part)
        block = part[start:end]
        has_req = "requestBody:" in block
        req_ex = False
        if has_req:
            rb = block.split("requestBody:")[1]
            rb = rb.split("responses:")[0] if "responses:" in rb else rb
            req_ex = "examples:" in rb or "example:" in rb
        resp = block.split("responses:")[1] if "responses:" in block else ""
        r200 = "'200':" in resp
        ex200 = False
        if r200:
            seg = resp.split("'200':")[1]
            for code in ["'400'", "'401'", "'403'", "'404'", "'422'", "'500'"]:
                if code in seg:
                    seg = seg.split(code)[0]
                    break
            ex200 = "examples:" in seg or "example:" in seg
        errs = {c for c in ["400", "401", "403", "404", "422", "500"] if f"'{c}'" in block}
        tag = re.search(r"      - (\w+)", block)
        ops.append({
            "path": path,
            "method": method.upper(),
            "tag": tag.group(1) if tag else "",
            "req_ex": req_ex,
            "resp_ex": ex200,
            "errs": sorted(errs),
            "has_body": has_req,
        })

print("=== ALREADY COMPLETE (200 example + errors) ===")
for o in ops:
    if o["resp_ex"] and o["errs"]:
        print(f"{o['method']:6} {o['path']}  errors={o['errs']}")

print("\n=== PARTIAL ERRORS ONLY (has errors, missing 200 example) ===")
for o in ops:
    if o["errs"] and not o["resp_ex"]:
        print(f"{o['method']:6} {o['path']}  errors={o['errs']}")

print("\n=== HAS 200 EXAMPLE ONLY (no errors) ===")
for o in ops:
    if o["resp_ex"] and not o["errs"]:
        print(f"{o['method']:6} {o['path']}")

print("\n=== HAS REQUEST EXAMPLE (all) ===")
for o in ops:
    if o["has_body"] and o["req_ex"]:
        print(f"{o['method']:6} {o['path']}")

print(f"\nTotal operations: {len(ops)}")
print(f"Missing 200 response examples: {sum(1 for o in ops if not o['resp_ex'])}")
print(f"Missing any error response: {sum(1 for o in ops if not o['errs'])}")
print(f"Missing request examples: {sum(1 for o in ops if o['has_body'] and not o['req_ex'])}")
