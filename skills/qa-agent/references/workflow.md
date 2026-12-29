# Workflow (test basis → QA pack)

Review the story, identify what needs testing and design cases a tester can run. The pack describes planned coverage. It makes no claims about actual test results.

For specifications follow [input formats](input-formats.md) first. Substitute feature for story and requirement for AC throughout. Review rules directly, without imposing a persona or story template.

## 1. Intake

Record in `story-qa-pack.md` summary:

- Story title and slug
- Test basis (quote or paraphrase story + AC)
- Context factors: stakeholders, domain, technical hints, constraints
- Test levels in scope (default: component/API/UI as implied by story; state assumptions)

## 2. Static review

Apply [static-review-user-stories.md](static-review-user-stories.md). Findings feed clarifications and optional basis defect notes.

## 3. Clarifications (mandatory artifact)

Apply [clarifications.md](clarifications.md). Produce `clarifications.csv` even if empty (header row + single row: no clarifications, with justification in `Notes`).

## 4. Test analysis — conditions

For every acceptance criterion, including unclear ones, and each derived rule:

- Assign `COND-###`
- Write atomic **test conditions** (measurable, observable)
- Priority: H/M/L with one-line reason (risk or business)
- Note intended technique(s) from [test-design.md](test-design.md)

Identify **test basis defects** (ambiguity, contradiction, untestable AC). Log as clarifications and/or basis defect entries in markdown summary.

## 5. Test design — cases

For each condition, including planned cases that remain `BLOCKED`:

1. Concrete acceptance example for the expected path.
2. Negative and error handling.
3. Edge cases (boundaries, combinations, state).
4. Review implementation paths where available, likely failures, checklist items and exploratory charters per [test-design.md](test-design.md).

Each case: `TC-###`, links to `COND-###` and AC, steps, data, expected result, level/type, technique, status.

## 6. Traceability matrix

Build `matrix.csv` per [qa-matrix.md](qa-matrix.md). Each case traces to an AC. Each AC traces through a condition to at least one case.

## 7. Risks

Product-focused risks for implementing/testing this story ([risk-prioritization.md](risk-prioritization.md)). Link to cases that mitigate them.

## 8. Estimate

Story-level effort ranges in `estimate.csv`—not project-wide estimation. Increase uncertainty when blocking clarifications exist.

## 9. Deliver

Use the reserved folder for this story and follow the validation, Excel and batch reporting steps in [SKILL.md](../SKILL.md).
