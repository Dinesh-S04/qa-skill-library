# Choosing test cases

Start with the actual acceptance criteria. Walk through every technique below for each story. Use all that expose distinct behavior or risks. A simple display rule may need only an acceptance example and a checklist. Avoid manufacturing limits, branches or combinations to fill a quota.

In the report's **Design review**, connect each applicable technique to case IDs and the evidence that drove the choice. Group skipped techniques by reason. For a relevant technique blocked by missing information, record the question or missing artifact. Reassess when answers arrive.

## Collaborate on examples

Review who needs the feature, their goal and the business outcome. Compare the business, implementation and testing perspectives. Surface disagreements and propose clearer wording for confirmation. Preserve original criteria and distinguish proposed changes. Convert rule lists or Given/When/Then scenarios into observable examples.

Use `ATDD` for acceptance examples drafted for review before implementation. State the initial context, action and observable outcome. Start with success, then rejection and relevant quality constraints. Do not imply that stakeholders approved examples or that tests ran. Where a rule is ambiguous, draft the action and link a BLOCKED case to the question that decides the outcome.

## Behavior and data

| Signal | CSV label | What to design |
|---|---|---|
| Inputs or outputs fall into groups with the same behavior | `EP` | Identify distinct valid and invalid groups. Pick a representative from each, isolating invalid inputs so one error cannot mask another. |
| Ordered values change behavior at a limit | `2-value BVA` or `3-value BVA` | Establish precision and inclusivity first. For an integer minimum of 12, test 11 and 12 for the two sides, adding 13 for the three-point check. Repeat at upper limits. Record why the chosen spacing makes sense. |
| Multiple facts jointly determine the outcome | `Decision table` | Lay out feasible combinations and outcomes. Merge combinations only when the omitted inputs cannot change the result. Map each remaining rule to a case or explicit data row. Ask about missing outcomes. |
| History changes the response | `State transition` | List starting state, event, guard, resulting state and visible effect. Exercise each relevant valid transition and isolate invalid attempts, including retries and already-used states. |

## Implementation evidence

Use these only with supplied implementation details, pseudocode or a control-flow model. Tie cases to a requirement and cite the relevant code location or diagram node. A story alone cannot establish code coverage.

- `Statement` — identify executable steps and choose inputs that would reach each one, including early exits and error handlers. List unreachable or unverified steps.
- `Branch` — trace distinct control-flow edges. Design inputs for each decision outcome, switch route and loop entry/exit where feasible. Reaching every statement can still miss a branch.

Record intended paths only. Actual coverage requires execution evidence.

## Experience and investigation

- `Error guessing` — predict a specific failure from known defects or context, then design a focused probe. For example, retry after a timeout and check for duplicate effects.
- `Checklist-based` — turn relevant review items into observable checks. Consider roles, validation, accessibility, audit events and recovery. Exclude unrelated items.
- **Exploratory testing** — for unfamiliar behavior, interactions or residual uncertainty, propose a timeboxed charter in the report. Include target AC, mission, data, variations, observations to collect and a stopping point. Exploration requires runtime feedback. A charter alone never counts as a drafted case. Convert reproducible examples into cases using the applicable labels above.

## Final review

Check that each case has specific steps and a verifiable outcome or an explicit blocker. Each technique label must be demonstrated by its data, path or expected result. Use the exact CSV labels above, separated by semicolons. Combine labels when one case genuinely exercises several techniques. Add cases beyond the one-per-criterion minimum wherever outcomes differ. Record residual risks rather than claiming exhaustive coverage.
