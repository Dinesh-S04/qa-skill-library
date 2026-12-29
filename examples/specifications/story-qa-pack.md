# Feature QA Pack — Export saved note

**Slug:** `export-saved-note`  
**Pack name:** `Export-Saved-Note`

## Review summary

All three requirements have planned tests. Three cases are ready. TC-004 is blocked until the product owner defines the export timing target. No tests have run.

### Feature

Export a saved note. This snapshot covers [notes.yaml](notes.yaml) alone. The other inputs demonstrate alternative formats and a separate batch scenario.

### Requirements

- EXP-7 | notes.yaml | requirements[0] | Functional | Export a saved note as a UTF-8 text file.
- BR-2 | notes.yaml | requirements[1] | Business rule | Only the owner may export a saved note.
- REQ-001 | notes.yaml | quality.performance | Non-functional | Export should finish quickly.

## Design review

The source provides two IDs. REQ-001 is local. TC-001 uses a checklist to verify file format and content. TC-002 and TC-003 partition actors by ownership. TC-004 proposes a timing example for review. There is no numeric limit for boundary testing, no combination of independent decisions and no lifecycle or code to trace.

A follow-up ten-minute exploration of EXP-7 could vary line breaks, combining characters and scripts, recording byte differences until time expires or a mismatch is reproduced.

## Artifacts

[Clarification](clarifications.csv) · [Conditions](test-conditions.csv) · [Cases](test-cases.csv) · [Source matrix](matrix.csv) · [Risks](risks.csv) · [Estimate](estimate.csv)
