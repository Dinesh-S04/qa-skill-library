# QA / traceability matrix

Maintains traceability between **test basis** (story, AC) and **testware** (conditions, cases).

For specifications map each source location to a requirement, condition and case. Use the [specification columns](outputs-csv.md) and apply the same rules to requirement IDs. Trace each shared rule in every affected feature.

## Rules

- Map every case to each AC it actually checks, once per case/AC pair.
- Every AC listed in the story report requires a condition and at least one linked test case. A shared case must explicitly check each linked criterion. Add more cases for separate rules and outcomes.
- `BLOCKED` cases still appear with status `BLOCKED`—shows intended coverage pending answers.
- Columns must match [outputs-csv.md](outputs-csv.md) `matrix.csv`.

## Test levels (typical column)

Component, integration, API, UI, E2E, UAT—pick what fits the story and context.

## Test types (typical column)

Functional, regression, smoke, usability, security-oriented smoke, performance smoke—only when justified.

## Automation candidate

`Y` / `N` / `Partial` with brief note (e.g. API happy path automatable; visual judgment manual).
