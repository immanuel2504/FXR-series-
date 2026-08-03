import re
from pathlib import Path

text = Path(r"c:\Users\Admin\Desktop\FXR-Series\FXR90-rest-api.yaml").read_text(encoding="utf-8")
control_paths = ["/cloud/mode", "/cloud/start", "/cloud/stop", "/cloud/preSelection"]
parts = re.split(r"(?=^  /cloud/)", text, flags=re.M)

for part in parts[1:]:
    path = re.match(r"^  (/cloud/[^\n:]+)", part).group(1)
    if path not in control_paths:
        continue
    for m in re.finditer(r"^    (get|put|post|delete):\n", part, re.M):
        method = m.group(1).upper()
        start = m.start()
        nxt = re.search(r"^    (get|put|post|delete):\n", part[m.end():], re.M)
        end = m.end() + nxt.start() if nxt else len(part)
        block = part[start:end]
        tags = re.findall(r"      - (\S+)", block)
        if "Control" not in tags:
            continue

        has_req = "requestBody:" in block
        req_names = []
        if has_req:
            rb = block.split("requestBody:")[1].split("responses:")[0]
            if "examples:" in rb:
                req_names = re.findall(r"^              ([A-Za-z0-9_ \-]+):\n", rb.split("examples:", 1)[1], re.M)
            elif "example:" in rb:
                req_names = ["(single example)"]

        resp = block.split("responses:")[1] if "responses:" in block else ""
        seg200 = resp.split("'200':")[1] if "'200':" in resp else ""
        for code in ["'400'", "'401'", "'403'", "'404'", "'422'", "'500'"]:
            if code in seg200:
                seg200 = seg200.split(code)[0]
                break
        resp_names = []
        if "examples:" in seg200:
            resp_names = re.findall(r"^              ([A-Za-z0-9_ \-]+):\n", seg200.split("examples:", 1)[1], re.M)
        elif "example:" in seg200:
            resp_names = ["(single example)"]
        elif "content:" not in seg200 and "description:" in seg200:
            resp_names = ["(200 OK only — no content/schema/example)"]
        elif not seg200.strip():
            resp_names = ["(missing 200)"]

        errs = []
        for c in ["400", "401", "403", "404", "422", "500"]:
            if f"'{c}':" in block:
                eseg = block.split(f"'{c}':", 1)[1]
                has_ex = "examples:" in eseg.split("\n        '", 1)[0] or "example:" in eseg.split("\n        '", 1)[0]
                errs.append(f"{c}{'+ex' if has_ex else ''}")

        print(f"\n{method} {path}")
        print(f"  request examples ({len(req_names)}): {req_names or 'NONE'}")
        print(f"  200 response examples ({0 if resp_names and resp_names[0].startswith('(') else len(resp_names)}): {resp_names or 'NONE'}")
        print(f"  error responses: {errs or 'NONE'}")
