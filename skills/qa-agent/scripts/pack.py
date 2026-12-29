"""Reserve a story or feature folder and validate packs without Excel dependencies."""
import argparse
import csv
from pathlib import Path
import re
import sys
from collections import Counter

SCHEMA = Path(__file__).resolve().parents[1] / "references" / "outputs-csv.md"
HEADERS = {name: header.split(",") for name, header in re.findall(
    r"### ([\w-]+\.csv)\n\n```text\n(.+)", SCHEMA.read_text(encoding="utf-8"))}
STATUSES = ("READY", "ASSUMPTION", "BLOCKED")
SPEC_COLUMNS = {"RelatedAC": "RelatedRequirement", "AcceptanceCriterionId": "RequirementId",
                "AcceptanceCriterionSummary": "RequirementSummary"}
SOURCE_FIELDS = ["Source", "Location", "Kind"]
TECHNIQUES = {"EP", "2-value BVA", "3-value BVA", "Decision table", "State transition",
              "Statement", "Branch", "Error guessing", "Checklist-based", "ATDD"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def reserve(summary, story_id):
    words = re.findall(r"[^\W_]+", summary)
    require(len(words) == 3, "Provide exactly three summary words")
    title = "-".join(w if w.isupper() else w.capitalize() for w in words)
    prefix = re.sub(r"[^\w.-]+", "-", story_id).strip("._-")
    require(prefix or not story_id, "Unusable story ID")
    prefix = prefix + "-" if prefix else ""
    require(len((prefix + title).encode()) <= 150, "Shorten the pack name")
    root = Path("qa-artifacts")
    require(not root.is_symlink(), "Refusing a symlinked artifact root")
    root.mkdir(exist_ok=True)
    for n in range(1, 10000):
        suffix = "" if n == 1 else f"-{n}"
        folder = root / (prefix + title.lower() + suffix)
        try:
            folder.mkdir()
        except FileExistsError:
            continue
        name = prefix + title + suffix
        (folder / "story-qa-pack.md").write_text(
            f"**Slug:** `{folder.name}`  \n**Pack name:** `{name}`\n", encoding="utf-8")
        return folder
    raise ValueError("Too many duplicate names")


def read_basis(report):
    """Read an independent inventory before looking at the generated tests."""
    require(not report.is_symlink(), "Unexpected report symlink")
    text = report.read_text(encoding="utf-8-sig")
    sections = re.split(r"(?im)^### (Acceptance criteria|Requirements)[ \t]*$", text)
    require(len(sections) == 3, "Expected exactly one Acceptance criteria or Requirements section")
    spec = sections[1].lower() == "requirements"
    body = re.split(r"(?m)^#{1,6} ", sections[2], maxsplit=1)[0]
    items = {}
    for line in body.splitlines():
        if not line.strip():
            continue
        if spec:
            require(line.startswith("- "), "Use '- ID | Source | Location | Kind | Requirement'")
            fields = [v.strip() for v in line[2:].split("|", 4)]
            require(len(fields) == 5 and all(fields), "Missing requirement or source detail")
            key, source, location, kind, summary = fields
            require(key not in items and ";" not in key, f"Duplicate or ambiguous requirement ID: {key}")
            require(kind in ("Functional", "Non-functional", "Business rule"), f"{key}: invalid kind")
            require(not re.search(r"[/\\]", source) and source not in (".", ".."),
                    f"{key}: use a source label, not a path")
            items[key] = (source, location, kind, summary)
            continue
        match = re.fullmatch(r"\s*(?:(?:[-*]|\d+[.)])\s+)?(AC-?\d+)(?:\s*:\s*|\s+)\S.*",
                             line.replace("**", "").replace("`", ""))
        require(match, "Use one criterion per line, e.g. '- AC-001: The user can sign in.'")
        key = match[1]
        require(key not in items, f"Duplicate acceptance criterion: {key}")
        items[key] = None
    require(items, "Empty test basis")
    return spec, items


def read_pack(folder):
    require(not folder.is_symlink(), "Unexpected pack symlink")
    require(len(HEADERS) == 6, "Expected six schemas in outputs-csv.md")
    spec, items = read_basis(folder / "story-qa-pack.md")
    data = {}
    for filename, header in HEADERS.items():
        if spec:
            header = [SPEC_COLUMNS.get(k, k) for k in header]
            if filename == "matrix.csv":
                header.extend(SOURCE_FIELDS)
        path = folder / filename
        require(not path.is_symlink(), f"Unexpected symlink: {filename}")
        with path.open(encoding="utf-8-sig", newline="") as source:
            reader = csv.reader(source, strict=True)
            require(next(reader, None) == header, f"{filename}: invalid header")
            rows = []
            for row in reader:
                require(len(row) == len(header), f"{filename}:{reader.line_num}: invalid width")
                rows.append(dict(zip(header, row)))
            require(rows, f"{filename}: missing data")
            data[filename] = rows
    validate(data, items, spec)
    return data


def links(field):
    return {v.strip() for v in field.split(";") if v.strip()}


def validate(data, items, spec):
    criteria = set(items)
    related = "RelatedRequirement" if spec else "RelatedAC"
    def index(filename, key):
        rows = data[filename]
        result = {r[key].strip(): r for r in rows}
        require("" not in result and len(result) == len(rows), f"Missing or duplicate {key}")
        return result

    cases = index("test-cases.csv", "TestCaseId")
    conditions = index("test-conditions.csv", "ConditionId")
    risks = index("risks.csv", "RiskId")
    questions = index("clarifications.csv", "ClarificationId")
    for key, q in questions.items():
        if q["Status"] == "N/A":
            require(len(questions) == 1 and q["Notes"].strip(), "Explain the empty clarification log")
        else:
            require(q["Severity"] in ("Blocking", "Non-blocking") and
                    q["Status"] in ("Open", "Resolved"), f"{key}: invalid clarification")
    for estimate in data["estimate.csv"]:
        require(estimate["Complexity"] in ("S", "M", "L") and
                estimate["Confidence"] in ("Low", "Med", "High"), "Invalid estimate category")
        low, high = estimate["HoursMin"], estimate["HoursMax"]
        if low or high:
            require(0 <= float(low) <= float(high) < float("inf"), "Invalid estimate range")
    for key, r in risks.items():
        require(r["Category"] in ("Product", "Project") and
                all(r[k] in ("1", "2", "3") for k in ("Likelihood", "Impact")), f"{key}: invalid risk")
        require(links(r["LinkedTestCaseIds"]) <= cases.keys(), f"{key}: unknown case")
    for key, c in conditions.items():
        require(links(c["Techniques"]) and links(c["Techniques"]) <= TECHNIQUES,
                f"{key}: missing or unknown design technique")
        require(links(c["RiskLink"]) <= risks.keys(), f"{key}: unknown risk")
        require(c["Priority"] in ("H", "M", "L"), f"{key}: invalid priority")

    expected = set()
    for key, case in cases.items():
        require(re.fullmatch(r"TC-\d+", case["TestCaseId"]) and case["Title"].strip() and case["Steps"].strip(),
                f"{key}: expected a TC identifier, title and steps")
        condition = conditions.get(case["ConditionId"])
        acs = links(case[related])
        require(condition and acs and acs <= links(condition[related]), f"{key}: condition/basis mismatch")
        techniques = links(case["Technique"])
        require(techniques and techniques <= links(condition["Techniques"]),
                f"{key}: missing technique or mismatch with condition")
        require(case["Priority"] in ("H", "M", "L"), f"{key}: invalid priority")
        ids = links(case["LinkedClarificationId"])
        require(ids <= questions.keys(), f"{key}: unknown clarification")
        pending = [questions[i] for i in ids if questions[i]["Status"] == "Open"]
        blocking = any(q["Severity"] == "Blocking" for q in pending)
        if spec:
            for q in pending:
                require(acs & links(q[related]), f"{key}: unrelated open clarification")
        status = "BLOCKED" if blocking else "ASSUMPTION" if pending else "READY"
        require(case["Status"] == status, f"{key}: expected {status} from linked clarifications")
        if status == "ASSUMPTION":
            require(all(q["ProposedAssumption"].strip() for q in pending), f"{key}: missing assumption")
        if status != "BLOCKED":
            require(case["ExpectedResult"].strip(), f"{key}: missing expected result")
        expected.update((key, ac) for ac in acs)

    covered = set()
    for row in data["matrix.csv"]:
        key, ac = row["TestCaseId"], basis_id(row)
        if spec:
            details = tuple(row[k] for k in SOURCE_FIELDS + ["RequirementSummary"])
            require(items.get(ac) == details, f"{ac}: source or requirement differs from report")
        require(key and row["Status"] != "GAP", f"{ac}: a test case is required")
        require(key in cases and all(row[k] == cases[key][k] for k in
                ("ConditionId", "Status", "Priority", "TestLevel", "TestType", "Technique")),
                f"{key}: inconsistent matrix row")
        require((key, ac) not in covered, f"{key}: duplicate matrix link")
        covered.add((key, ac))
    require(covered == expected, f"Matrix coverage mismatch: {sorted(covered ^ expected)}")
    known = {ac for _, ac in covered}
    require(criteria <= known, f"Missing test cases for: {sorted(criteria - known)}")
    require(known <= criteria, f"Undeclared basis IDs: {sorted(known - criteria)}")
    for item in [*conditions.values(), *questions.values()]:
        require(links(item[related]) <= known, f"Unmapped basis ID in {item[related]}")
    if spec:
        for qid, q in questions.items():
            if q["Status"] == "Open" and q["Severity"] == "Blocking":
                affected = links(q[related])
                blocked = {ac for key, ac in covered if qid in links(cases[key]["LinkedClarificationId"])}
                require(affected and affected <= blocked, f"{qid}: missing blocked requirement case")


def basis_id(row):
    return row["RequirementId"] if "RequirementId" in row else row["AcceptanceCriterionId"]


def metrics(data):
    counts = Counter(r["Status"] for r in data["test-cases.csv"])
    counts["Cases"] = len(data["test-cases.csv"])
    counts["Items"] = len({basis_id(row) for row in data["matrix.csv"]})
    counts["Open"] = sum(q["Status"] == "Open" for q in data["clarifications.csv"])
    counts["Blocking"] = sum(q["Status"] == "Open" and q["Severity"] == "Blocking"
                             for q in data["clarifications.csv"])
    return counts


def process(folders, export=None):
    fields = ("Cases", *STATUSES, "Open", "Blocking", "Items")
    print("Story or feature", *fields, sep=" | ")
    totals = Counter()
    failed = False
    for folder in folders:
        try:
            data = read_pack(folder)
            counts = metrics(data)
            totals.update(counts)
            print(folder.name, *(counts[k] for k in fields), sep=" | ")
            matrix = data["matrix.csv"]
            planned = {basis_id(r) for r in matrix}
            ready = {basis_id(r) for r in matrix if r["Status"] == "READY"}
            if planned - ready:
                print("No READY case:", ", ".join(sorted(planned - ready)))
            if export:
                export(folder, data)
        except (ValueError, OSError, csv.Error) as exc:
            print(f"{folder.name}: {exc}", file=sys.stderr)
            failed = True
    if len(folders) > 1:
        print("Validated total", *(totals[k] for k in fields), sep=" | ")
    return int(failed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init")
    init.add_argument("summary")
    init.add_argument("--story-id", default="")
    commands.add_parser("check").add_argument("folders", nargs="+", type=Path)
    args = parser.parse_args()
    if args.command == "check":
        sys.exit(process(args.folders))
    try:
        print(reserve(args.summary, args.story_id))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
