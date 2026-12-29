# Note export and archive

## Compare formats

In separate chats, ask the agent to analyze just one of [notes.txt](notes.txt), [notes.yaml](notes.yaml) or [notes.md](notes.md). For a fourth run, paste the contents of notes.txt directly. These are alternative representations of the same feature.

| ID | Obligation | TXT line | YAML path | Markdown |
|---|---|---:|---|---|
| EXP-7 | UTF-8 text export | 2 | requirements[0] | First data row |
| BR-2 | Owner-only export | 3 | requirements[1] | Second data row |
| REQ-001 | Export timing | 4 | quality.performance | Performance section |

Expect three covered items per run. The timing rule lacks an ID and a measurable threshold. The local ID is REQ-001 and its timing case should be blocked. Case counts may vary by design. Verify each source in the matrix.

The [worked report](story-qa-pack.md), six CSVs and [workbook](Export-Saved-Note-QA-Pack.xlsx) use only notes.yaml.

## Combine sources

Ask qa-agent to analyze notes.txt and [changes.yml](changes.yml) together and paste this additional requirement for note archive.

> ARCH-3: An archived note is read-only.

Check for two folders. Export has EXP-7, BR-2, REQ-001 and EXPORT-12. Archive has ARCH-1, ARCH-2 and ARCH-3. Trace ARCH-3 to the pasted text and both archive state transitions to changes.yml. In strict mode any feature with open blocking questions should stop at clarification.
