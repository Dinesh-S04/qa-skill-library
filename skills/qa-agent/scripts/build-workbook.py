"""Validate one or more QA packs and export a shareable snapshot for each."""
import argparse
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from textwrap import wrap

from pack import metrics, process, require

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    from openpyxl.utils.exceptions import IllegalCharacterError
except ImportError:
    print("Excel unavailable. Install with: python -m pip install -r "
          f'"{Path(__file__).with_name("requirements.txt")}"', file=sys.stderr)
    sys.exit(2)

NAVY, TEAL, WHITE = "163149", "09675F", "FFFFFF"
GOOD, WARN, STOP = ("D9F3E9", "075548"), ("FFF0C9", "744500"), ("FFE0DA", "8B2727")
COLORS = {"READY": GOOD, "Resolved": GOOD, "ASSUMPTION": WARN, "Open": WARN,
          "BLOCKED": STOP, "Blocking": STOP, "H": STOP, "M": WARN, "L": GOOD}


def paint(cell, background, foreground, size=10, bold=False):
    cell.fill = PatternFill("solid", fgColor=background)
    cell.font = Font(name="Calibri", size=size, bold=bold, color=foreground)
    cell.alignment = Alignment(vertical="center", wrap_text=True, indent=1)


def dashboard(sheet, name, data):
    sheet.title = "Summary"
    sheet.sheet_view.showGridLines = False
    sheet.column_dimensions["A"].width = 31
    sheet.column_dimensions["B"].width = 15
    sheet.column_dimensions["C"].width = 54
    spec = "RequirementId" in data["matrix.csv"][0]
    heading = "QA  /  SPECIFICATION REVIEW" if spec else "QA  /  STORY REVIEW"
    for row, title, bg in [(1, heading, NAVY), (2, name, TEAL)]:
        sheet.merge_cells(start_row=row, start_column=1, end_row=row, end_column=3)
        sheet.row_dimensions[row].height = 36 if row == 1 else 64
        paint(sheet.cell(row, 1, title), bg, WHITE, 15, True)
    counts = metrics(data)
    summary = [
        ("Test cases", counts["Cases"], "Distinct designs across requirements" if spec else "Distinct designs across all acceptance criteria"),
        ("Ready", counts["READY"], "Expected result defined. Execution is separate."),
        ("Assumption", counts["ASSUMPTION"], "Confirm the documented assumptions."),
        ("Blocked", counts["BLOCKED"], "Resolve linked blockers before execution."),
        ("Open questions", counts["Open"], "All unresolved clarifications"),
        ("Open blockers", counts["Blocking"], "Questions that prevent a definite outcome"),
        ("Conditions", len(data["test-conditions.csv"]), "Testable behaviors and boundaries"),
        ("Risks", len(data["risks.csv"]), "See Risks for impact and mitigation."),
        ("Requirements with cases" if spec else "Criteria with cases", counts["Items"], "Includes planned cases awaiting clarification."),
    ]
    sheet.append(["Review metric", "Count", "Interpretation"])
    for cell in sheet[3]:
        paint(cell, NAVY, WHITE, bold=True)
    sheet.row_dimensions[3].height = 26
    for i, (label, value, note) in enumerate(summary, 4):
        sheet.row_dimensions[i].height = 36
        bg = "EFF5F8" if i % 2 == 0 else WHITE
        paint(sheet.cell(i, 1, label), bg, NAVY, 11, True)
        colors = COLORS.get(label.upper(), (bg, NAVY)) if value else (bg, NAVY)
        paint(sheet.cell(i, 2, value), *colors, 14, True)
        paint(sheet.cell(i, 3, note), bg, NAVY)
    sheet.merge_cells("A13:C13")
    paint(sheet["A13"], TEAL, WHITE)
    sheet["A13"] = "Snapshot of the six CSV files. Regenerate after edits to refresh counts."
    sheet.row_dimensions[13].height = 28


def write_table(sheet, rows):
    sheet.sheet_view.showGridLines = False
    sheet.freeze_panes = "A2"
    sheet.sheet_properties.tabColor = TEAL
    widths = {}
    for col, key in enumerate(rows[0], 1):
        longest = max(len(line) for row in rows for line in row[key].split("\n"))
        width = max(15, len(key) + 6, min(54, longest + 5))
        widths[key] = width
        sheet.column_dimensions[get_column_letter(col)].width = width
        paint(sheet.cell(1, col, key), NAVY, WHITE, bold=True)
    sheet.row_dimensions[1].height = 32
    for i, row in enumerate(rows, 2):
        height = 1
        for j, (key, value) in enumerate(row.items(), 1):
            require(len(value) <= 32767, f"{sheet.title} row {i}: Excel cell too long")
            cell = sheet.cell(i, j, value.replace("\r\n", "\n"))
            # Force even formula-like and Excel error-like input to literal text.
            cell.data_type = "s"
            if key in ("HoursMin", "HoursMax", "Likelihood", "Impact") and re.fullmatch(
                    r"[0-9]{1,8}(?:\.[0-9]{1,4})?", value):
                cell.value = float(value)
            colors = COLORS.get(value) if key in ("Priority", "Level", "Severity", "Status") else None
            bg = "EFF5F8" if i % 2 == 0 else WHITE
            paint(cell, *(colors or (bg, NAVY)), bold=bool(colors) or j == 1)
            lines = sum(max(1, len(wrap(line, int((widths[key] - 4) * 0.85))))
                        for line in value.split("\n"))
            height = max(height, lines)
        sheet.row_dimensions[i].height = min(409, 14 + height * 16)
    sheet.auto_filter.ref = sheet.dimensions


def export(folder, data):
    report = folder / "story-qa-pack.md"
    require(not report.is_symlink(), "Unexpected report symlink")
    text = report.read_text(encoding="utf-8") if report.exists() else ""
    match = re.search(r"^\*\*Pack name:\*\* `([^`]+)`", text, re.M)
    require(match or "**Pack name:**" not in text, "Malformed pack name in report")
    name = match[1] if match else "-".join(w.capitalize() for w in folder.name.split("-"))
    require(re.fullmatch(r"[\w][\w.-]*", name), "Invalid pack name")
    output = folder / f"{name}-QA-Pack.xlsx"
    require(not output.is_symlink(), "Unexpected workbook symlink")
    workbook = Workbook()
    workbook.properties.creator = "QA Skill Library"
    try:
        dashboard(workbook.active, name, data)
        for filename, rows in data.items():
            title = Path(filename).stem.replace("-", " ").title()
            write_table(workbook.create_sheet(title), rows)
        with TemporaryDirectory(dir=folder) as staging:
            temp = Path(staging) / output.name
            workbook.save(temp)
            temp.replace(output)
    except IllegalCharacterError as exc:
        raise ValueError("Unsupported control character in CSV text") from exc
    print(f"Wrote {output.name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folders", nargs="+", type=Path)
    sys.exit(process(parser.parse_args().folders, export))
