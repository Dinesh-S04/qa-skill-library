<!-- For specifications use Feature QA Pack and replace the story and AC sections with Feature and Requirements per references/input-formats.md. Remove this comment. -->
# Story QA Pack — {{TITLE}}

**Slug:** `{{SLUG}}`  
**Pack name:** `{{PACK_NAME}}`  
**Generated:** {{DATE}}  
**Skill:** qa-agent

## Executive summary

| Metric | Count |
|--------|------:|
| Blocking clarifications | |
| Non-blocking clarifications | |
| Test conditions | |
| Test cases — READY | |
| Test cases — ASSUMPTION | |
| Test cases — BLOCKED | |

**Verdict:** {{One paragraph: readiness to refine, execute tests, or resolve blockers first.}}

**Artifact files:**

- `clarifications.csv`
- `test-conditions.csv`
- `test-cases.csv`
- `matrix.csv`
- `risks.csv`
- `estimate.csv`
- {{Link the generated workbook only on success}}

## Test basis

### User story

{{Original ID if supplied, title and story}}

### Acceptance criteria

- AC-001: {{First criterion. Repeat for every criterion with a unique ID.}}

### Context

{{SDLC, levels, dependencies, NFRs provided}}

## Clarifications

> Full table: `clarifications.csv`

{{Optional markdown table mirror}}

## Design review

{{Map techniques to case IDs and rationale. Explain exclusions and add any exploratory charters.}}

## Test conditions

> Full table: `test-conditions.csv`

## Test cases

> Full table: `test-cases.csv`

**Execution note:** Do not run `BLOCKED` cases until linked clarifications are resolved.

## Traceability matrix

> Full table: `matrix.csv`

{{Count AC with linked cases / total AC. List AC without any READY case separately.}}

## Risks

> Full table: `risks.csv`

## Estimate

> Full table: `estimate.csv`

## Basis defects (optional)

{{Only if formal basis defects documented}}

## Assumptions log

{{Aggregate ASSUMPTION cases and non-blocking CL rows}}
