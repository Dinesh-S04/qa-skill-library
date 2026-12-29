# Contributing

Use fictional stories and synthetic data. Keep private QA packs, personal details, local paths and third-party material you lack permission to share out of pull requests. Explain the behavior change and how you verified it.

Set up the Excel environment in the [README](README.md), then run from the project root

```bash
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python skills/qa-agent/scripts/pack.py check examples/email-password-reset-* examples/specifications
```

The validator reads headers from [outputs-csv.md](skills/qa-agent/references/outputs-csv.md). Update the examples and regression checks together when changing the schema. For skill changes, try the two-story README prompt in an empty workspace. Confirm separate packs, local traceability, dependency notes and accurate totals. Repeat with CSV only and strict mode.

For specification changes, run the [format and batch scenarios](examples/specifications/README.md) in fresh workspaces. Compare the actual inventory to each source. The unit tests cover normalized packs, so this independent reading step checks extraction and feature grouping.
