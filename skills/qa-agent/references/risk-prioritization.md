# Risk and prioritization

## Product vs project

| Type | Focus for this skill |
|------|----------------------|
| **Product risk** | Quality of the feature under test—primary for story packs |
| **Project risk** | Schedule, resources—only if user context mentions them |

## Product risk analysis (lightweight)

For each risk: description, likelihood (1–3), impact (1–3), level (e.g. H if product of L×I ≥ threshold or judgment), **effect on test scope** (deeper testing, specific techniques), mitigation/testing response, linked `TC-###`.

## Test case priority

Align case `Priority` (H/M/L) with:

- Risk-based ordering
- AC importance stated or inferred
- Blocking clarification dependency (blocked cases lowest execution priority)

## Estimate interaction

Higher blocking clarification count → lower confidence on estimate; widen ranges in `estimate.csv`.
