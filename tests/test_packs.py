import csv
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/qa-agent/scripts"
BEFORE = ROOT / "examples/email-password-reset-before"
AFTER = ROOT / "examples/email-password-reset-after"
EXCEL = SCRIPTS / "build-workbook.py"
PACK = SCRIPTS / "pack.py"
SHEETS = ["Summary", "Clarifications", "Test Conditions", "Test Cases", "Matrix", "Risks", "Estimate"]


class Packs(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=ROOT)
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)

    def cli(self, *args, success=True):
        result = subprocess.run([sys.executable, "-B", *args], cwd=self.work,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr + result.stdout)
        return result

    def new(self, *args, source=BEFORE):
        path = self.work / self.cli("-S", PACK, "init", *args).stdout.strip()
        report = source / "story-qa-pack.md"
        criteria = report.read_text(encoding="utf-8").split("### Acceptance criteria")[1].split("##")[0]
        with (path / "story-qa-pack.md").open("a", encoding="utf-8") as f:
            f.write("\n### Acceptance criteria" + criteria)
        for csv_file in source.glob("*.csv"):
            shutil.copy(csv_file, path)
        return path

    def test_batch_and_collision(self):
        first = self.new("UPI payment processing", "--story-id", "PAY-42")
        other = self.new("UPI payment processing", "--story-id", "PAY-42", source=AFTER)
        self.assertEqual(first.name, "PAY-42-upi-payment-processing")
        self.assertEqual(other.name, first.name + "-2")
        result = self.cli(EXCEL, first, other)
        self.assertIn("Validated total | 33 | 20 | 0 | 13 | 6 | 6 | 8", result.stdout)
        self.assertEqual(result.stdout.count("No READY case: AC-003"), 1)
        for folder, suffix, counts in [(first, "", [16, 3, 0, 13, 6, 6]), (other, "-2", [17, 17, 0, 0, 0, 0])]:
            wb = load_workbook(folder / f"PAY-42-UPI-Payment-Processing{suffix}-QA-Pack.xlsx")
            self.assertEqual([wb.active[f"B{i}"].value for i in range(4, 10)], counts)
        self.cli(PACK, "init", "only two", success=False)
        self.assertEqual(self.new("email password reset", "--story-id", "../../ticket").parent,
                         self.work / "qa-artifacts")

    def test_regenerate_and_preserve_on_error(self):
        folder = self.new("email password reset")
        output = folder / "Email-Password-Reset-QA-Pack.xlsx"
        self.cli(EXCEL, folder)
        for path in AFTER.glob("*.csv"):
            shutil.copy(path, folder)
        self.cli(EXCEL, folder)
        self.assertEqual(load_workbook(output).active["B5"].value, 17)
        snapshot = output.read_bytes()
        (folder / "matrix.csv").write_text("wrong header\n")
        other = self.new("send reset link")
        self.cli(EXCEL, folder, other, success=False)
        self.assertTrue((other / "Send-Reset-Link-QA-Pack.xlsx").exists())
        self.assertEqual(output.read_bytes(), snapshot)

    def test_no_excel_dependency(self):
        folder = self.new("email password reset")
        before = {p: p.read_bytes() for p in folder.iterdir()}
        self.assertIn("pip install", self.cli("-S", EXCEL, folder, success=False).stderr)
        self.cli("-S", PACK, "check", folder)
        self.assertEqual(before, {p: p.read_bytes() for p in folder.iterdir()})

    def test_invalid_links_and_schema(self):
        folder = self.new("email password reset")
        for file, original, changed in [
            ("test-cases", "BLOCKED,CL-001", "BLOCKED,CL-999"), ("matrix", "READY", "BLOCKED"),
            ("risks", "TC-002", "TC-999"), ("test-conditions", "RISK-001", "RISK-999"),
            ("matrix", "AC-001", "AC-999"), ("test-cases", "TC-002", "TC-001"),
            ("estimate", "Static review", "Extra,field"), ("estimate", "0.5,1", "2,1"),
            ("clarifications", "Open", "Resolved")]:
            with self.subTest(file=file, original=original):
                path = folder / (file + ".csv")
                source = (BEFORE / path.name).read_text()
                self.assertIn(original, source)
                path.write_text(source.replace(original, changed, 1))
                self.cli(PACK, "check", folder, success=False)
                path.write_text(source)
        (folder / "risks.csv").unlink()
        self.cli(EXCEL, folder, success=False)
        self.assertFalse(list(folder.glob("*.xlsx")))

    def test_literal_cells(self):
        folder = self.new("email password reset")
        path = folder / "test-cases.csv"
        path.write_text(path.read_text().replace("Request reset from login page", "=1+1"))
        self.cli(EXCEL, folder)
        wb = load_workbook(next(folder.glob("*.xlsx")))
        cell = wb["Test Cases"]["D2"]
        self.assertEqual((cell.value, cell.data_type), ("=1+1", "s"))
        self.assertNotEqual(wb["Test Cases"]["M2"].fill, wb["Test Cases"]["M5"].fill)

    def test_assumptions_and_gaps(self):
        folder = self.new("reset user password")
        log = folder / "clarifications.csv"
        with log.open() as f:
            rows = list(csv.DictReader(f))
        rows[0].update(Severity="Non-blocking", ProposedAssumption="Use delivery time")
        with log.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)
        for filename in ("test-cases.csv", "matrix.csv"):
            path = folder / filename
            path.write_text(path.read_text().replace(",BLOCKED,", ",ASSUMPTION,", 3))
        out = self.cli(EXCEL, folder)
        self.assertIn("16 | 3 | 3 | 10 | 6 | 5 | 4", out.stdout)
        wb = load_workbook(next(folder.glob("*.xlsx")))
        self.assertEqual(wb.active["B12"].value, 4)
        with (folder / "matrix.csv").open("a") as f:
            csv.writer(f).writerow(["AC-005", "New rule"] + [""] * 7 + ["GAP", "See CL-001"])
        self.assertIn("AC-005", self.cli(EXCEL, folder, success=False).stderr)

    def test_report_is_independent_coverage_source(self):
        folder = self.new("reset user password")
        report = folder / "story-qa-pack.md"
        original = report.read_text()
        for line in ["- AC-005: Send confirmation", "- AC-001: Duplicate", "- Missing ID"]:
            report.write_text(original + "\n" + line)
            self.cli(PACK, "check", folder, success=False)
            self.cli(EXCEL, folder, success=False)
            self.assertFalse(list(folder.glob("*.xlsx")))
        report.write_text(original.replace("AC-001", "AC-009"))
        self.cli(PACK, "check", folder, success=False)
        report.write_text("### Acceptance criteria\n")
        self.cli(PACK, "check", folder, success=False)
        report.unlink()
        self.cli(PACK, "check", folder, success=False)

    def test_declared_techniques_and_short_ac_ids(self):
        folder = self.new("reset user password")
        for path in folder.iterdir():
            text = path.read_text().replace("AC-001", "AC1")
            if path.name in ("test-conditions.csv", "test-cases.csv", "matrix.csv"):
                text = text.replace("State transition", "Statement;Branch;ATDD", 1)
            path.write_text(text)
        self.cli(PACK, "check", folder)

    def test_case_design_evidence(self):
        folder = self.new("reset user password")
        for name, old, new in [
            ("test-cases", "State transition", ""),
            ("test-cases", "State transition", "Branch"),
            ("test-conditions", "State transition", "Unknown"),
            ("test-cases", "Request reset from login page", ""),
        ]:
            path = folder / (name + ".csv")
            original = path.read_text()
            path.write_text(original.replace(old, new, 1))
            self.cli(PACK, "check", folder, success=False)
            path.write_text(original)

    def test_unsafe_output_name_and_symlink(self):
        folder = self.new("reset user password")
        report = folder / "story-qa-pack.md"
        original = report.read_text()
        report.write_text(original.replace("Reset-User-Password", "../escaped"))
        self.cli(EXCEL, folder, success=False)
        self.assertFalse(list(self.work.rglob("*.xlsx")))
        report.write_text(original)
        output = folder / "Reset-User-Password-QA-Pack.xlsx"
        output.symlink_to(report)
        self.cli(EXCEL, folder, success=False)
        self.assertEqual(report.read_text(), original)

    def test_public_demo(self):
        path = AFTER / "Email-Password-Reset-QA-Pack.xlsx"
        wb = load_workbook(path)
        self.assertEqual(wb.sheetnames, SHEETS)
        self.assertEqual(wb.active["B5"].value, 17)
        self.assertEqual(wb.active["B9"].value, 0)
        self.assertEqual(wb.active["B12"].value, 4)
        with zipfile.ZipFile(path) as archive:
            for file in archive.namelist():
                self.assertNotRegex(archive.read(file), rb"/Users/|/home/|[A-Za-z]:\\Users\\|<f>")
        for sheet in wb.worksheets[1:]:
            self.assertEqual(sheet.freeze_panes, "A2")
            self.assertEqual(sheet.auto_filter.ref, sheet.dimensions)
            self.assertTrue(sheet["A2"].alignment.wrap_text)
            with (AFTER / (sheet.title.lower().replace(" ", "-") + ".csv")).open(encoding="utf-8") as f:
                self.assertEqual(list(csv.reader(f)), [["" if v is None else str(v) for v in row]
                                                      for row in sheet.values])

    def spec(self):
        folder = self.work / "export-saved-note"
        folder.mkdir()
        for path in (ROOT / "examples/specifications").iterdir():
            if path.suffix == ".csv" or path.name == "story-qa-pack.md":
                shutil.copy(path, folder)
        return folder

    def test_mixed_pack_types_and_optional_dependency(self):
        spec = self.spec()
        story = self.new("reset user password", source=AFTER)
        result = self.cli("-S", PACK, "check", spec, story)
        self.assertIn("Validated total | 21 | 20 | 0 | 1 | 1 | 1 | 7", result.stdout)
        self.assertIn("No READY case: REQ-001", result.stdout)
        self.cli("-S", EXCEL, spec, success=False)
        self.assertFalse(list(spec.glob("*.xlsx")))
        self.cli(EXCEL, spec, story)
        self.assertEqual(load_workbook(next(story.glob("*.xlsx"))).active["B12"].value, 4)
        wb = load_workbook(next(spec.glob("*.xlsx")))
        self.assertEqual(wb.sheetnames, SHEETS)
        self.assertIn("SPECIFICATION", wb.active["A1"].value)
        self.assertEqual(wb.active["B12"].value, 3)
        self.assertEqual(wb["Matrix"]["M5"].value, "quality.performance")
        example = load_workbook(ROOT / "examples/specifications/Export-Saved-Note-QA-Pack.xlsx")
        for sheet in wb:
            self.assertEqual(list(sheet.values), list(example[sheet.title].values))
            self.assertFalse(any(c.data_type == "f" for row in sheet for c in row))

    def test_missing_requirement_rejects_only_affected_feature(self):
        folder = self.spec()
        report = folder / "story-qa-pack.md"
        report.write_text(report.read_text().replace("## Design review",
            "- EXTRA | archive.yml | feature[1] | Business rule | Archived notes are read-only.\n\n## Design review"))
        other = self.new("reset user password")
        result = self.cli(EXCEL, folder, other, success=False)
        self.assertIn("Missing test cases for: ['EXTRA']", result.stderr)
        self.assertFalse(list(folder.glob("*.xlsx")))
        self.assertTrue(list(other.glob("*.xlsx")))

    def test_invalid_spec_sources_and_blocker_links(self):
        folder = self.spec()
        for filename, old, new in [
            ("story-qa-pack.md", "BR-2 |", "EXP-7 |"),
            ("story-qa-pack.md", "| notes.yaml |", "| ../notes.yaml |"),
            ("story-qa-pack.md", "quality.performance", ""),
            ("matrix.csv", "notes.yaml", "other.yaml"),
            ("matrix.csv", "requirements[0]", "requirements[1]"),
            ("matrix.csv", "UTF-8", "ASCII"),
            ("matrix.csv", "Non-functional", "Functional"),
            ("test-cases.csv", "RelatedRequirement", "RelatedAC"),
            ("clarifications.csv", "REQ-001", "EXP-7"),
            ("clarifications.csv", "REQ-001", "REQ-001;BR-2"),
        ]:
            with self.subTest(filename=filename, changed=old):
                path = folder / filename
                original = path.read_text()
                self.assertIn(old, original)
                path.write_text(original.replace(old, new, 1))
                self.cli("-S", PACK, "check", folder, success=False)
                path.write_text(original)

    def test_equivalent_inventory_sources(self):
        folder = self.spec()
        report = folder / "story-qa-pack.md"
        matrix = folder / "matrix.csv"
        originals = [p.read_text() for p in (report, matrix)]
        for source, locations in [
            ("notes.txt", ["line 2", "line 3", "line 4"]),
            ("notes.md", ["row 1", "row 2", "Performance"]),
            ("Pasted 1", ["paragraph 1", "paragraph 2", "paragraph 3"]),
        ]:
            for path, text in zip((report, matrix), originals):
                text = text.replace("notes.yaml", source)
                for old, new in zip(["requirements[0]", "requirements[1]", "quality.performance"], locations):
                    text = text.replace(old, new)
                path.write_text(text)
            self.assertIn("4 | 3 | 0 | 1 | 1 | 1 | 3", self.cli("-S", PACK, "check", folder).stdout)

    def test_multi_source_feature_with_custom_ids(self):
        folder = self.spec()
        for path in folder.iterdir():
            text = path.read_text().replace("BR-2", "Access.Owner_002")
            text = text.replace("notes.yaml | requirements[1]", "policy.yml | roles.owner")
            text = text.replace("notes.yaml,requirements[1]", "policy.yml,roles.owner")
            path.write_text(text)
        self.cli(EXCEL, folder)
        matrix = load_workbook(next(folder.glob("*.xlsx")))["Matrix"]
        self.assertEqual(matrix["A3"].value, "Access.Owner_002")
        self.assertEqual(matrix["L3"].value, "policy.yml")
        self.assertEqual(matrix["M3"].value, "roles.owner")
