import re
from pathlib import Path
from collections import defaultdict

text = Path(r"c:\Users\Admin\Desktop\FXR-Series\FXR90-rest-api.yaml").read_text(encoding="utf-8")
parts = re.split(r"(?=^  /cloud/)", text, flags=re.M)

rows = []
for part in parts[1:]:
    path = re.match(r"^  (/cloud/[^\n:]+)", part).group(1)
    for m in re.finditer(r"^    (get|put|post|delete):\n", part, re.M):
        method = m.group(1).upper()
        start = m.start()
        nxt = re.search(r"^    (get|put|post|delete):\n", part[m.end() :], re.M)
        end = m.end() + nxt.start() if nxt else len(part)
        block = part[start:end]
        tag_m = re.search(r"      - (\S+)", block)
        tag = tag_m.group(1) if tag_m else ""

        def section(name):
            if f"{name}:" not in block:
                return ""
            seg = block.split(f"{name}:", 1)[1]
            if "responses:" in seg:
                seg = seg.split("responses:", 1)[0]
            return seg

        req = section("requestBody")
        resp = block.split("responses:", 1)[1] if "responses:" in block else ""

        def count_examples(seg):
            if not seg:
                return 0, "none"
            if "examples:" in seg:
                sub = seg.split("examples:", 1)[1]
                names = re.findall(r"^              (\w[\w-]*):\n", sub, re.M)
                return len(names), "named"
            if "example:" in seg:
                return 1, "single"
            return 0, "none"

        req_n, req_kind = count_examples(req)
        resp200 = ""
        if "'200':" in resp:
            seg = resp.split("'200':", 1)[1]
            for code in ["'400'", "'401'", "'403'", "'404'", "'422'", "'500'"]:
                if code in seg:
                    seg = seg.split(code, 1)[0]
                    break
            resp200 = seg
        resp_n, resp_kind = count_examples(resp200)

        err_codes = [c for c in ["400", "401", "403", "404", "422", "500"] if f"'{c}'" in block]
        err_example_count = 0
        for c in err_codes:
            seg = resp.split(f"'{c}':", 1)[1] if f"'{c}':" in resp else ""
            if seg:
                n, _ = count_examples(seg.split("\n        '", 1)[0] if "\n        '" in seg else seg)
                err_example_count += n

        has_body = "requestBody:" in block
        rows.append({
            "method": method,
            "path": path,
            "tag": tag,
            "has_body": has_body,
            "req_n": req_n,
            "req_kind": req_kind,
            "resp_n": resp_n,
            "resp_kind": resp_kind,
            "err_codes": err_codes,
            "err_example_count": err_example_count,
        })

# Customer priority: endpoints where ONE example is not enough
# Score: complex config endpoints, multiple modes/options, customer confusion likely

CUSTOMER_MULTI_EXAMPLE = {
    "/cloud/localRestLogin": "Login success + auth failure",
    "/cloud/mode": "Simple vs verbose GET; portal vs inventory vs custom PUT modes",
    "/cloud/start": "RFID-only vs RFID+BLE vs applyImpinjGen2X",
    "/cloud/stop": "Stop all vs selective stop scenarios",
    "/cloud/config": "GPIO-LED vs READER-GATEWAY partial updates",
    "/cloud/cloudConfig": "Import full cloud config",
    "/cloud/network": "Ethernet static vs DHCP vs WiFi vs cellular",
    "/cloud/region": "Set region with/without LBT and channel selection",
    "/cloud/app-led": "Each color + flash + duration combinations",
    "/cloud/gpo": "Each port HIGH/LOW",
    "/cloud/logs": "Enable/disable different log types",
    "/cloud/certificates": "Install server vs client vs app cert",
    "/cloud/caCertificates/{caname}": "Install CA cert",
    "/cloud/apps/install": "Install from HTTP vs SFTP",
    "/cloud/apps/{appname}/pass-through": "Different app commands",
    "/cloud/impinjGen2X": "fastID, tagFocus, tagProtect, tagQuieting variants",
    "/cloud/ble-config": "Enable/disable, protocol filters, RSSI filter",
    "/cloud/cableLossCompensation": "Single port vs multiple ports",
    "/cloud/eSimConfig": "add/enable/disable/delete profile",
    "/cloud/os": "OS upgrade from URL",
    "/cloud/preSelection": "Enable vs disable rxSawFilter",
    "/cloud/pass-through": "MQTT pass-through payloads",
    "/cloud/setdataToRG": "Send data to radio gateway",
    "/cloud/updatePassword": "admin vs rfidadm password change",
    "/cloud/timeZone": "Different timezone selections",
    "/cloud/ntpServer": "Primary/secondary NTP",
    "/cloud/hostName": "Set hostname",
    "/cloud/wifiNetworks": "Scan results vary by environment",
    "/cloud/status": "Active vs inactive inventory, BLE on/off",
    "/cloud/readerCapabilities": "FXR90 capability snapshot",
    "/cloud/readPoints": "Available antenna ports",
}

print("=== NEEDS MORE EXAMPLES (customer view: 0 or only 1 example) ===\n")
need_more = []
for r in rows:
    key = r["path"]
    note = CUSTOMER_MULTI_EXAMPLE.get(key, "")
    req_weak = r["has_body"] and r["req_n"] <= 1
    resp_weak = r["resp_n"] <= 1
    err_weak = len(r["err_codes"]) == 0 or r["err_example_count"] == 0

    # Focus on customer-facing gaps: weak request OR response examples
    if req_weak or resp_weak:
        need_more.append({**r, "note": note, "req_weak": req_weak, "resp_weak": resp_weak, "err_weak": err_weak})

# Sort: both req+resp weak first, then by tag
need_more.sort(key=lambda x: (-(x["req_weak"] and x["resp_weak"]), -x["req_n"], x["path"]))

for r in need_more:
    gaps = []
    if r["req_weak"] and r["has_body"]:
        gaps.append(f"request={r['req_n']} ({r['req_kind']})")
    if r["resp_weak"]:
        gaps.append(f"response={r['resp_n']} ({r['resp_kind']})")
    if r["err_weak"]:
        gaps.append(f"errors={r['err_codes'] or 'none'}")
    print(f"{r['method']:6} {r['path']}")
    print(f"       tag={r['tag']}  |  {' | '.join(gaps)}")
    if r["note"]:
        print(f"       customer scenarios: {r['note']}")
    print()

print("=== ALREADY HAS MULTIPLE NAMED EXAMPLES (good reference) ===\n")
for r in rows:
    if r["req_n"] >= 2 or r["resp_n"] >= 2:
        print(f"{r['method']:6} {r['path']}  req={r['req_n']} resp={r['resp_n']}")

print("\n=== SUMMARY ===")
single_req = sum(1 for r in rows if r["has_body"] and r["req_n"] == 1)
multi_req = sum(1 for r in rows if r["has_body"] and r["req_n"] >= 2)
no_req_ex = sum(1 for r in rows if r["has_body"] and r["req_n"] == 0)
single_resp = sum(1 for r in rows if r["resp_n"] == 1)
multi_resp = sum(1 for r in rows if r["resp_n"] >= 2)
no_resp_ex = sum(1 for r in rows if r["resp_n"] == 0)
print(f"Request examples:  {multi_req} multi, {single_req} single-only, {no_req_ex} none")
print(f"Response examples: {multi_resp} multi, {single_resp} single-only, {no_resp_ex} none")
print(f"Endpoints needing more customer examples (0-1 req or resp): {len(need_more)}")
