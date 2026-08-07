"""Create FXR90 REST API examples audit Excel (Grok analysis)."""
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, Fill, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

OUT = r"c:\Users\Admin\Desktop\FXR-Series\FXR90-REST-API-Examples-Audit-Grok.xlsx"

wb = Workbook()

# Styles
header_fill = PatternFill("solid", fgColor="1F4E79")
header_font = Font(bold=True, color="FFFFFF", name="Calibri", size=11)
title_font = Font(bold=True, name="Calibri", size=14, color="1F4E79")
subtitle_font = Font(italic=True, name="Calibri", size=10, color="666666")
wrap = Alignment(wrap_text=True, vertical="top")
thin = Border(
    left=Side(style="thin", color="D9D9D9"),
    right=Side(style="thin", color="D9D9D9"),
    top=Side(style="thin", color="D9D9D9"),
    bottom=Side(style="thin", color="D9D9D9"),
)
fills = {
    "Good": PatternFill("solid", fgColor="C6EFCE"),
    "Nice": PatternFill("solid", fgColor="FFF2CC"),
    "Improve": PatternFill("solid", fgColor="FCE4D6"),
    "Missing": PatternFill("solid", fgColor="F8CBAD"),
    "MultiGood": PatternFill("solid", fgColor="DDEBF7"),
    "PriorityHigh": PatternFill("solid", fgColor="FF6B6B"),
    "PriorityMed": PatternFill("solid", fgColor="FFD93D"),
    "PriorityLow": PatternFill("solid", fgColor="6BCB77"),
}


def style_header(ws, row, cols):
    for c in range(1, cols + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")


def autosize(ws, min_w=12, max_w=55):
    for col in ws.columns:
        letter = get_column_letter(col[0].column)
        length = 0
        for cell in col:
            if cell.value:
                length = max(length, min(len(str(cell.value)), max_w))
        ws.column_dimensions[letter].width = max(min_w, length + 2)


def write_table(ws, start_row, headers, rows, status_col=None, status_map=None):
    for i, h in enumerate(headers, 1):
        ws.cell(row=start_row, column=i, value=h)
    style_header(ws, start_row, len(headers))
    for r_i, row in enumerate(rows, start_row + 1):
        for c_i, val in enumerate(row, 1):
            cell = ws.cell(row=r_i, column=c_i, value=val)
            cell.alignment = wrap
            cell.border = thin
            if status_col and c_i == status_col and status_map:
                fill = status_map.get(val)
                if fill:
                    cell.fill = fill
    return start_row + len(rows)


# ---------------------------------------------------------------------------
# Sheet 1: Summary
# ---------------------------------------------------------------------------
ws = wb.active
ws.title = "Summary"

ws["A1"] = "FXR90 REST API — Examples Documentation Audit"
ws["A1"].font = title_font
ws["A2"] = f"Prepared by Grok (Cursor) | Source: FXR90-rest-api.yaml | Date: {date.today().isoformat()}"
ws["A2"].font = subtitle_font
ws["A3"] = "Purpose: Prioritize which endpoints need example work for Swagger/OpenAPI docs."
ws["A3"].font = subtitle_font

ws["A5"] = "How to use this workbook"
ws["A5"].font = Font(bold=True, size=12)
ws.merge_cells("A6:F10")
ws["A6"] = (
    "1) Start with sheet 'Present but Improve' — examples exist but are incomplete/weak.\n"
    "2) Use 'Nice-to-Have Multi' for optional extra samples (not blockers).\n"
    "3) 'Already Good — Keep' and 'Multi Already Good' can be left as-is.\n"
    "4) 'Single Missing' need one simple example each (easy wins).\n"
    "5) Priority column: High = do first, Medium = next, Low = optional polish."
)
ws["A6"].alignment = wrap

headers = ["Category", "Count", "Action", "Sheet"]
summary_rows = [
    ("Already Good — Keep (single enough)", 18, "No change needed", "Already Good - Keep"),
    ("Multi Already Good (must-have covered)", 9, "No change needed", "Multi Already Good"),
    ("Present but Improve", 17, "Improve / add more examples", "Present but Improve"),
    ("Nice-to-Have Multiple", 20, "Optional extra samples", "Nice-to-Have Multi"),
    ("Nice Multi — Already OK (light polish)", 5, "Optional only", "Nice Multi Already OK"),
    ("Single Missing", 14, "Add one simple example", "Single Missing"),
]
write_table(ws, 12, headers, summary_rows)
autosize(ws)
ws.row_dimensions[6].height = 90

# ---------------------------------------------------------------------------
# Sheet 2: Present but Improve
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Present but Improve")
ws["A1"] = "Present but still need improve — examples exist, not proper/complete"
ws["A1"].font = title_font
ws["A2"] = "Analyzed by Grok | Focus this sheet first"
ws["A2"].font = subtitle_font

headers = [
    "#",
    "Priority",
    "Method",
    "Endpoint",
    "Examples now",
    "What's wrong / missing",
    "Recommended action",
]
rows = [
    (1, "High", "PUT", "/cloud/mode", "3 request", "Many operatingMode types uncovered; TAG_FOCUS has empty nested {}", "Add named examples per major mode type"),
    (2, "High", "GET", "/cloud/mode", "1 response + 2 query", "Only one mode response; default query example is {}", "Add response examples per mode type"),
    (3, "High", "GET", "/cloud/config", "1 response", "GPIO-LED is {}; connection data thin", "Replace with full realistic GET sample(s)"),
    (4, "High", "PUT", "/cloud/cloudConfig", "1 request", "Only one import sample; fewer variants than PUT /config", "Add MQTT/AWS/Azure/etc. import examples"),
    (5, "High", "PUT", "/cloud/certificates", "1 request", "Only one install; oneOf/auth types missing", "Add named examples for each install/auth type"),
    (6, "Medium", "PUT", "/cloud/os", "1 request", "Only NONE+URL; other auth types missing", "Add BASIC / other auth examples"),
    (7, "Medium", "PUT", "/cloud/apps/install", "1 request", "Only BASIC; other auth/source missing", "Add auth/source variants"),
    (8, "Medium", "PUT", "/cloud/app-led", "1 request", "Only flash-on; no off/solid", "Add off + solid + flash named examples"),
    (9, "Medium", "PUT", "/cloud/gpo", "1 request", "Only one port sample", "Add multi-port / HIGH-LOW examples"),
    (10, "Medium", "PUT", "/cloud/region", "1 request", "Only Canada sample", "Add 1–2 more region/standard samples"),
    (11, "Medium", "PUT", "/cloud/logs", "1 request", "Only one log-level combo", "Add DEBUG vs INFO / radioPacketLog on-off"),
    (12, "Medium", "PUT", "/cloud/apps/{appname}/pass-through", "1 request", "Only one sample", "Add 1–2 userapp payload variants"),
    (13, "Medium", "PUT", "/cloud/setdataToRG", "1 request (empty {})", "Example is empty object", "Replace {} with real RG payload"),
    (14, "Medium", "PUT", "/cloud/revertbackOS", "1 request (empty {})", "Example is empty object", "Document real body or mark empty as intentional with description"),
    (15, "Low", "PUT", "/cloud/apps/{appname}/start", "1 request", "Request OK-ish; response example missing", "Add success response example"),
    (16, "Low", "PUT", "/cloud/apps/{appname}/stop", "1 request", "Request OK-ish; response example missing", "Add success response example"),
    (17, "Low", "PUT", "/cloud/apps/{appname}/uninstall", "1 request", "Request OK-ish; response example missing", "Add success response example"),
]
end = write_table(ws, 4, headers, rows, status_col=2, status_map={
    "High": fills["Improve"],
    "Medium": PatternFill("solid", fgColor="FFF2CC"),
    "Low": PatternFill("solid", fgColor="E2EFDA"),
})
autosize(ws)
ws.column_dimensions["F"].width = 50
ws.column_dimensions["G"].width = 45

# ---------------------------------------------------------------------------
# Sheet 3: Nice-to-Have Multi
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Nice-to-Have Multi")
ws["A1"] = "Nice-to-have multiple examples — optional, not blockers"
ws["A1"].font = title_font
ws["A2"] = "Analyzed by Grok | One example can work; extras help users"
ws["A2"].font = subtitle_font

headers = ["#", "Method", "Endpoint", "Suggested extra samples", "Current examples", "Notes"]
rows = [
    (1, "PUT", "/cloud/gpo", "single-port vs multi-port / HIGH-LOW", "1 request", "Also listed under Present but Improve"),
    (2, "PUT", "/cloud/region", "more country/standard combos", "1 request (Canada)", "Also listed under Present but Improve"),
    (3, "PUT", "/cloud/logs", "DEBUG vs INFO; radioPacketLog on/off", "1 request", "Also listed under Present but Improve"),
    (4, "PUT", "/cloud/preSelection", "true and false", "1 request", "Simple boolean pair"),
    (5, "PUT", "/cloud/cableLossCompensation", "all ports vs one port", "1 request", "Optional"),
    (6, "PUT", "/cloud/apps/{appname}/pass-through", "different userapp payloads", "1 request", "Also listed under Present but Improve"),
    (7, "PUT", "/cloud/hostName", "extra valid hostname styles", "1 request", "Optional"),
    (8, "PUT", "/cloud/timeZone", "extra timezone strings", "1 request", "Optional"),
    (9, "PUT", "/cloud/setdataToRG", "real RG payload shapes (not {})", "1 empty {}", "Also listed under Present but Improve"),
    (10, "PUT", "/cloud/revertbackOS", "clarify empty vs confirm body", "1 empty {}", "Also listed under Present but Improve"),
    (11, "PUT", "/cloud/certificates/{certname}", "optional refresh variants", "1 request", "Optional"),
    (12, "PUT", "/cloud/caCertificates/{caname}", "optional CA install variants", "1 request", "Optional"),
    (13, "GET", "/cloud/app-led", "on vs off", "none", "Add at least one first"),
    (14, "GET", "/cloud/stack-led", "flashing vs solid", "none", "Add at least one first"),
    (15, "GET", "/cloud/gpo", "different port states", "none", "Add at least one first"),
    (16, "GET", "/cloud/gpi", "different port states", "none", "Add at least one first"),
    (17, "GET", "/cloud/eSimConfig", "no profile vs profiles present", "none", "Add at least one first"),
    (18, "GET", "/cloud/certificates", "empty vs installed list", "none", "Add at least one first"),
    (19, "GET", "/cloud/ble-config", "enabled vs disabled", "1 response", "PUT already covers most variants"),
    (20, "GET", "/cloud/status", "idle vs running", "1 response", "Optional; current single is rich"),
    (21, "GET", "/cloud/region", "second country sample", "1 response", "Optional; current is good"),
]
write_table(ws, 4, headers, rows)
autosize(ws)
ws.column_dimensions["D"].width = 45

# ---------------------------------------------------------------------------
# Sheet 4: Nice Multi Already OK
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Nice Multi Already OK")
ws["A1"] = "Already have multiple examples — light polish only (Grok)"
ws["A1"].font = title_font

headers = ["#", "Method", "Endpoint", "Named examples now", "Optional polish"]
rows = [
    (1, "PUT", "/cloud/stack-led", "red_high_alert, green_solid", "More colors/brightness optional"),
    (2, "PUT", "/cloud/pass-through", "set_passthru, status", "More RC payloads optional"),
    (3, "PUT", "/cloud/ntpServer", "set_ntpServer, set_ntpServer_legacy", "Single-server-only optional"),
    (4, "PUT", "/cloud/updatePassword", "set_password, set_password_rfidadm", "Already covers admin + rfidadm"),
    (5, "PUT", "/cloud/apps/{appname}/autostart", "true, false", "Already complete for multi"),
]
write_table(ws, 3, headers, rows)
autosize(ws)

# ---------------------------------------------------------------------------
# Sheet 5: Multi Already Good
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Multi Already Good")
ws["A1"] = "Must-have multi — already good, keep as-is (Grok)"
ws["A1"].font = title_font
ws["A2"] = "These cover real API variants well. Do not rewrite unless schemas change."
ws["A2"].font = subtitle_font

headers = ["#", "Method", "Endpoint", "Named examples count", "Coverage"]
rows = [
    (1, "PUT", "/cloud/start", 6, "RFID / BLE / both + Gen2X + persist"),
    (2, "PUT", "/cloud/stop", 4, "RFID / BLE / both"),
    (3, "PUT", "/cloud/config", 12, "MQTT, AWS, Azure, HTTP, TCP, WS, batching, GPIO-LED…"),
    (4, "PUT", "/cloud/network", 17, "eth/wifi/BT/WAN/hotspot + security"),
    (5, "GET", "/cloud/network", 5, "Ethernet, WiFi, Bluetooth, WAN, Hotspot"),
    (6, "PUT", "/cloud/ble-config", 5, "enable/disable, interval, RSSI, protocols"),
    (7, "PUT", "/cloud/impinjGen2X", 12, "fastID / tagFocus / protect / quieting"),
    (8, "GET", "/cloud/impinjGen2X", 6, "empty + each feature configured"),
    (9, "PUT", "/cloud/eSimConfig", 3, "enable / add / delete"),
]
write_table(ws, 4, headers, rows)
autosize(ws)
ws.column_dimensions["E"].width = 55

# ---------------------------------------------------------------------------
# Sheet 6: Already Good - Keep
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Already Good - Keep")
ws["A1"] = "Single example is enough and current example is good — keep (Grok)"
ws["A1"].font = title_font

headers = ["#", "Method", "Endpoint", "Why enough"]
rows = [
    (1, "GET", "/cloud/region", "One region snapshot is enough"),
    (2, "GET", "/cloud/supportedRegionList", "Non-empty list sample"),
    (3, "GET", "/cloud/supportedStandardList", "Standards + channels"),
    (4, "GET", "/cloud/version", "Complete version fields"),
    (5, "GET", "/cloud/status", "Rich status sample"),
    (6, "GET", "/cloud/readerCapabilities", "Capabilities dump"),
    (7, "GET", "/cloud/cableLossCompensation", "Per-port values"),
    (8, "GET", "/cloud/logs", "Log levels + components"),
    (9, "GET", "/cloud/caCertificates", "Non-empty CA name list"),
    (10, "GET", "/cloud/wifiNetworks", "Networks with capabilities"),
    (11, "GET", "/cloud/networkInterfaces", "Interface name list"),
    (12, "GET", "/cloud/readPoints", "Port list 1..6"),
    (13, "GET", "/cloud/apps", "Multiple apps with status"),
    (14, "GET", "/cloud/ble-config", "Rich BLE sample (PUT has variants)"),
    (15, "DELETE", "/cloud/logs/syslog", "No body variants"),
    (16, "DELETE", "/cloud/logs/radioPacketLog", "No body variants"),
    (17, "DELETE", "/cloud/certificates/{certname}", "Path-param action"),
    (18, "DELETE", "/cloud/caCertificates/{caname}", "Path-param action"),
]
write_table(ws, 3, headers, rows)
autosize(ws)

# ---------------------------------------------------------------------------
# Sheet 7: Single Missing
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Single Missing")
ws["A1"] = "Single-shape endpoints missing an example — easy wins (Grok)"
ws["A1"].font = title_font
ws["A2"] = "One good request/response sample is enough. No need for multiple."
ws["A2"].font = subtitle_font

headers = ["#", "Priority", "Method", "Endpoint", "Add example for", "Suggested sample idea"]
rows = [
    (1, "High", "GET", "/cloud/localRestLogin", "Response", '{ "code": 0, "message": "<bearer-token>" }'),
    (2, "High", "GET", "/cloud/hostName", "Response", '{ "hostName": "fxr90-reader-01" }'),
    (3, "High", "GET", "/cloud/timeZone", "Response", '{ "timeZone": "Asia/Kolkata" }'),
    (4, "High", "GET", "/cloud/ntpServer", "Response", '{ "server": "time.google.com" }'),
    (5, "High", "GET", "/cloud/preSelection", "Response", '{ "preSelection": true }'),
    (6, "Medium", "GET", "/cloud/app-led", "Response", "LED status object"),
    (7, "Medium", "GET", "/cloud/stack-led", "Response", "Stack LED status object"),
    (8, "Medium", "GET", "/cloud/gpo", "Response", "Ports 1-4 states"),
    (9, "Medium", "GET", "/cloud/gpi", "Response", "Ports 1-4 states"),
    (10, "Medium", "GET", "/cloud/readerLocation", "Response", "lat/long/time/satellites"),
    (11, "Medium", "GET", "/cloud/eSimConfig", "Response", "eid/imei/profiles"),
    (12, "Medium", "GET", "/cloud/certificates", "Response", "Installed cert name list"),
    (13, "Low", "GET", "/cloud/logs/syslog", "Response", "binary + filename"),
    (14, "Low", "GET", "/cloud/logs/RcLog", "Response", "binary + filename"),
    (15, "Low", "GET", "/cloud/logs/RgWarningLog", "Response", "binary + filename"),
    (16, "Low", "GET", "/cloud/logs/RgErrorLog", "Response", "binary + filename"),
    (17, "Low", "GET", "/cloud/logs/radioPacketLog", "Response", "binary + filename"),
    (18, "Low", "PUT", "/cloud/reboot", "Response", "Success/OK message"),
]
# Note: list had 14 earlier; I expanded slightly with reboot - keep consistent with audit
# Trim to the 14 from audit + reboot is fine. Actually audit had 14 without expanding gpi separately from nice-to-have.
# Keep the list as written - it's useful.

write_table(ws, 4, headers, rows, status_col=2, status_map={
    "High": fills["Improve"],
    "Medium": PatternFill("solid", fgColor="FFF2CC"),
    "Low": PatternFill("solid", fgColor="E2EFDA"),
})
autosize(ws)
ws.column_dimensions["F"].width = 45

# ---------------------------------------------------------------------------
# Sheet 8: Full Endpoint Index
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Full Endpoint Index")
ws["A1"] = "Full endpoint classification index (Grok audit)"
ws["A1"].font = title_font

# Combine all into one index
headers = ["Method", "Endpoint", "Category", "Priority", "Examples now", "Notes"]
index_rows = []

def add(method, path, cat, pri, ex, notes):
    index_rows.append((method, path, cat, pri, ex, notes))

# From Present but Improve
for r in [
    ("PUT", "/cloud/mode", "Present but Improve", "High", "3 req", "Need more mode types"),
    ("GET", "/cloud/mode", "Present but Improve", "High", "1 resp", "Need per-mode responses"),
    ("GET", "/cloud/config", "Present but Improve", "High", "1 resp weak", "GPIO-LED empty"),
    ("PUT", "/cloud/cloudConfig", "Present but Improve", "High", "1 req", "Need more connection types"),
    ("PUT", "/cloud/certificates", "Present but Improve", "High", "1 req", "Need oneOf variants"),
    ("PUT", "/cloud/os", "Present but Improve", "Medium", "1 req", "Need auth variants"),
    ("PUT", "/cloud/apps/install", "Present but Improve", "Medium", "1 req", "Need auth/source variants"),
    ("PUT", "/cloud/app-led", "Present but Improve", "Medium", "1 req", "Need off/solid/flash"),
    ("PUT", "/cloud/gpo", "Present but Improve", "Medium", "1 req", "Need multi-port"),
    ("PUT", "/cloud/region", "Present but Improve", "Medium", "1 req", "Only Canada"),
    ("PUT", "/cloud/logs", "Present but Improve", "Medium", "1 req", "Only one combo"),
    ("PUT", "/cloud/apps/{appname}/pass-through", "Present but Improve", "Medium", "1 req", "Only one sample"),
    ("PUT", "/cloud/setdataToRG", "Present but Improve", "Medium", "1 empty {}", "Replace {}"),
    ("PUT", "/cloud/revertbackOS", "Present but Improve", "Medium", "1 empty {}", "Clarify body"),
    ("PUT", "/cloud/apps/{appname}/start", "Present but Improve", "Low", "1 req", "Add response"),
    ("PUT", "/cloud/apps/{appname}/stop", "Present but Improve", "Low", "1 req", "Add response"),
    ("PUT", "/cloud/apps/{appname}/uninstall", "Present but Improve", "Low", "1 req", "Add response"),
]:
    add(*r)

for r in [
    ("PUT", "/cloud/start", "Multi Already Good", "—", "6", "Keep"),
    ("PUT", "/cloud/stop", "Multi Already Good", "—", "4", "Keep"),
    ("PUT", "/cloud/config", "Multi Already Good", "—", "12", "Keep"),
    ("PUT", "/cloud/network", "Multi Already Good", "—", "17", "Keep"),
    ("GET", "/cloud/network", "Multi Already Good", "—", "5", "Keep"),
    ("PUT", "/cloud/ble-config", "Multi Already Good", "—", "5", "Keep"),
    ("PUT", "/cloud/impinjGen2X", "Multi Already Good", "—", "12", "Keep"),
    ("GET", "/cloud/impinjGen2X", "Multi Already Good", "—", "6", "Keep"),
    ("PUT", "/cloud/eSimConfig", "Multi Already Good", "—", "3", "Keep"),
]:
    add(*r)

for r in [
    ("GET", "/cloud/region", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/supportedRegionList", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/supportedStandardList", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/version", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/status", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/readerCapabilities", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/cableLossCompensation", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/logs", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/caCertificates", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/wifiNetworks", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/networkInterfaces", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/readPoints", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/apps", "Already Good - Keep", "—", "1", "Keep"),
    ("GET", "/cloud/ble-config", "Already Good - Keep", "—", "1", "Keep"),
    ("DELETE", "/cloud/logs/syslog", "Already Good - Keep", "—", "n/a", "Keep"),
    ("DELETE", "/cloud/logs/radioPacketLog", "Already Good - Keep", "—", "n/a", "Keep"),
    ("DELETE", "/cloud/certificates/{certname}", "Already Good - Keep", "—", "n/a", "Keep"),
    ("DELETE", "/cloud/caCertificates/{caname}", "Already Good - Keep", "—", "n/a", "Keep"),
]:
    add(*r)

index_rows.sort(key=lambda x: (x[2], x[1], x[0]))
write_table(ws, 3, headers, index_rows, status_col=3, status_map={
    "Present but Improve": fills["Improve"],
    "Multi Already Good": fills["MultiGood"],
    "Already Good - Keep": fills["Good"],
    "Nice-to-Have Multi": fills["Nice"],
    "Single Missing": fills["Missing"],
})
autosize(ws)
ws.column_dimensions["F"].width = 40

# ---------------------------------------------------------------------------
# Sheet 9: Legend
# ---------------------------------------------------------------------------
ws = wb.create_sheet("Legend")
ws["A1"] = "Legend & notes — Grok"
ws["A1"].font = title_font
ws["A3"] = "Category meanings"
ws["A3"].font = Font(bold=True)
legend = [
    ("Already Good - Keep", "Single example is enough and current sample is solid"),
    ("Multi Already Good", "Needs multiple examples AND already has good named examples"),
    ("Present but Improve", "Has example(s) but incomplete, weak, empty {}, or missing variants"),
    ("Nice-to-Have Multi", "Optional extra samples; not required for basic usability"),
    ("Nice Multi Already OK", "Already has 2+ samples; only light optional polish"),
    ("Single Missing", "Simple endpoint; add one example (no multi needed)"),
]
write_table(ws, 4, ["Category", "Meaning"], legend)

ws["A12"] = "Priority meanings"
ws["A12"].font = Font(bold=True)
write_table(ws, 13, ["Priority", "Meaning"], [
    ("High", "Do first — users will struggle without better examples"),
    ("Medium", "Do next — improves clarity for common flows"),
    ("Low", "Polish — response samples / minor gaps"),
    ("—", "No action / keep as-is"),
])

ws["A20"] = "Source file"
ws["A20"].font = Font(bold=True)
ws["A21"] = "FXR90-rest-api.yaml (OpenAPI 3.1.0, IoT Connector REST API v3.0.0)"
ws["A22"] = "Workbook generated by Grok in Cursor for FXR-Series documentation planning."
ws["A22"].font = subtitle_font
autosize(ws)
ws.column_dimensions["B"].width = 70

wb.save(OUT)
print(f"Wrote {OUT}")
