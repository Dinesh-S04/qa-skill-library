# Static review — user stories and acceptance criteria

## User story

Check the **3 C’s**: Card (story text), Conversation (ask what’s missing from chat/context), Confirmation (AC).

Common format: *As a [role], I want [goal], so that [benefit]*.

**INVEST** (use as review lens):

| Letter | Check |
|--------|--------|
| Independent | Story can be delivered/tested without unresolved coupling |
| Negotiable | Leaves room to discuss the solution |
| Valuable | Benefit clear to a stakeholder |
| Estimable | Scope bounded enough to estimate |
| Small | Fits iteration; split if not |
| Testable | AC allow verification |

## Acceptance criteria

AC are **test conditions** at confirmation level. Classify format:

- **Scenario-oriented** — Given / When / Then (BDD-style)
- **Rule-oriented** — bullets, tables, input–output rules
- **Custom** — OK if unambiguous

AC should:

- Define scope
- Include positive and negative where relevant
- Be unambiguous and observable

## Definition of Ready (Agile)

Raise a **blocking** question when a missing detail prevents you from defining the expected result. Common gaps include

- No testable AC
- Missing roles or environments
- Unknown external dependency
- Critical NFR undefined

## Review output

- Clarifications (primary)
- Optional: short “basis defect” note in markdown (wording error, contradiction)—see [defect-report.md](defect-report.md) if reporting formally
