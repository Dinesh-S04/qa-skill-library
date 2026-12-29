# Defect reports on the test basis

Use when the story or AC contain **defects** (not just open questions): wrong logic, contradiction, untestable requirement treated as finalized spec.

Clarifications ask; **basis defects** state what is wrong in the basis.

## When to use

- Clear contradiction between AC
- AC copy-paste error
- Missing mandatory regulatory requirement user stated is in scope

## Optional CSV (markdown table in pack if no file)

If documenting formally in `story-qa-pack.md`:

| Field | Content |
|-------|---------|
| Title | Short summary |
| Test basis reference | AC id or story quote |
| Description | What is wrong |
| Severity | Perceived impact on quality |
| Recommendation | Suggested basis change |

Dynamic **failure** defect reports from execution are out of scope for this skill.