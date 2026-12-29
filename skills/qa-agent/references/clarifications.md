# Clarifications

Clarifications are a **required** deliverable. They implement static-review and collaboration practice on the test basis (user story, acceptance criteria).

## Must-raise triggers

Create a clarification row when any of the following appear:

- Vague or non-measurable terms (fast, secure, intuitive, soon, etc.)
- Missing error/negative behavior or validation rules
- Conflicts between story and AC or between ACs
- Untestable AC (no observable outcome)
- Missing data constraints (length, range, format, timezone, locale)
- Roles, permissions, or tenancy rules unspecified
- Dependencies (APIs, flags, third parties) not defined
- NFR mentioned without criterion
- Boundary not specified where BVA would apply
- “3 C’s” gap: conversation context missing and confirmation (AC) insufficient

## Severity

| Severity | Definition | Case/matrix impact |
|----------|------------|-------------------|
| **Blocking** | Cannot define correct expected result without an answer | Related rows `BLOCKED` |
| **Non-blocking** | Reasonable assumption possible; stakeholder should confirm | `ASSUMPTION` + link `CL-###` |

## Assumptions

- Only for **non-blocking** items.
- State assumption explicitly in `ProposedAssumption` column.
- Never assume security, legal, or financial rules without basis.

## CSV columns

See [outputs-csv.md](outputs-csv.md). IDs: `CL-001`, `CL-002`, …

## Empty log

Allowed only when:

- AC are testable and unambiguous,
- Negative/error behavior is specified or clearly derivable from domain standards the user stated,
- No conflicts found.

Document brief rationale in the `Notes` field on the single “none” row.