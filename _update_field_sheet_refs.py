"""Add api_field_details reference column to Field issues sheet."""
from pathlib import Path
import re

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(r"C:\Users\Admin\Desktop\FXR-Series")
OUT = ROOT / "Fixed_Reader_API_Unification_Not_Matches.xlsx"
OUT_ALT = ROOT / "Fixed_Reader_API_Unification_Review.xlsx"
TREE_DIR = ROOT / "api_field_details"

header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill("solid", fgColor="1F4E79")
link_fill = PatternFill("solid", fgColor="E2EFDA")
miss_fill = PatternFill("solid", fgColor="FCE4D6")
thin = Border(
    left=Side(style="thin", color="B0B0B0"),
    right=Side(style="thin", color="B0B0B0"),
    top=Side(style="thin", color="B0B0B0"),
    bottom=Side(style="thin", color="B0B0B0"),
)

existing = {p.name for p in TREE_DIR.glob("*.md") if p.name.lower() != "readme.md"}


def endpoint_to_base(method: str, endpoint: str) -> str:
    """GET /cloud/apps/{appname}/start -> GET_cloud_apps_appname_start"""
    ep = endpoint.strip().strip("/")
    # remove braces around path params
    ep = re.sub(r"\{([^}]+)\}", r"\1", ep)
    ep = ep.replace("/", "_")
    return f"{method.strip().upper()}_{ep}"


def resolve_refs(method: str, endpoint: str) -> str:
    base = endpoint_to_base(method, endpoint)
    candidates = [
        f"{base}.md",
        f"{base}_FXR_tree.md",
        f"{base}_FX9600_tree.md",
    ]
    found = [f"api_field_details/{name}" for name in candidates if name in existing]
    if found:
        return " | ".join(found)
    return "(no api_field_details file yet)"


wb = load_workbook(OUT)
ws = wb["2. Field issues"]

# Insert new column at 10 (after Issue clear = col 9), shift location note + team cols right
# Current: 9=Issue, 10=FX9600 location, 11-16=team
# New:     9=Issue, 10=API field details, 11=FX9600 location, 12-17=team
ws.insert_cols(10)

cell = ws.cell(4, 10, "API field details")
cell.font = header_font
cell.fill = header_fill
cell.alignment = Alignment(horizontal="center", wrap_text=True, vertical="center")
cell.border = thin

# Expand title merges
ws.merge_cells("A1:Q1")
ws.merge_cells("A2:Q2")
ws["A2"] = (
    "BOTH products share the path, but request/response fields differ (PARTIAL/DIFF). "
    "Use 'API field details' for full field trees. Vulcan/Starfish columns: fill Why / Needed? / How to fix."
)

for r in range(5, ws.max_row + 1):
    method = ws.cell(r, 2).value
    endpoint = ws.cell(r, 3).value
    if not method or not endpoint:
        continue
    ref = resolve_refs(str(method), str(endpoint))
    cell = ws.cell(r, 10, ref)
    cell.border = thin
    cell.alignment = Alignment(wrap_text=True, vertical="center")
    cell.fill = miss_fill if ref.startswith("(no") else link_fill

ws.column_dimensions["J"].width = 55
ws.auto_filter.ref = f"A4:{get_column_letter(ws.max_column)}{ws.max_row}"

try:
    wb.save(OUT)
    saved = OUT
except PermissionError:
    wb.save(OUT_ALT)
    saved = OUT_ALT

print("Saved", saved)
# report coverage
ok = miss = 0
for r in range(5, ws.max_row + 1):
    v = ws.cell(r, 10).value or ""
    if str(v).startswith("(no"):
        miss += 1
        print("MISSING", ws.cell(r, 2).value, ws.cell(r, 3).value)
    else:
        ok += 1
print(f"linked={ok} missing={miss}")
