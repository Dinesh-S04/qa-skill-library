# QA Skill Library

**v0.1.0 · Public preview**

*Grounded in established QA practices. A little obsessed with edge cases.*

Turn user stories, specifications or pasted requirements into reviewable QA packs. The [qa-agent skill](skills/qa-agent/SKILL.md) flags unclear rules, designs manual tests and traces each case to its source. It creates one folder per story or feature and summarizes the batch in chat.

## See the result

The [password reset prompt](skills/qa-agent/examples/sample-prompt.txt) leaves six questions open. A fictional product owner answers them in the second snapshot, which also adds an end-to-end reset case.

| Snapshot | Ready | Blocked | Open blockers |
|---|---:|---:|---:|
| [Initial review](examples/email-password-reset-before/story-qa-pack.md) | 3 | 13 | 6 |
| [After clarification](examples/email-password-reset-after/story-qa-pack.md) | 17 | 0 | 0 |

[Download the Excel example](examples/email-password-reset-after/Email-Password-Reset-QA-Pack.xlsx) to explore the summary and six filterable sheets. Ready means the expected result is defined. No application tests have run.

## Install on macOS or Linux

Open Terminal in the directory where you keep projects. With Git and your preferred agent installed, clone the library once.

```bash
git clone https://github.com/Dinesh-S04/qa-skill-library.git
cd qa-skill-library
```

Already cloned it? Open Terminal in the existing library directory instead. Choose one **user-level** install below. For each additional agent, check whether it already finds the skill before installing another copy.

| Agent and official guide | Set this in Terminal | Invoke in a fresh agent chat |
|---|---|---|
| [Cursor](https://cursor.com/docs/context/skills) | `agent_dir="$HOME/.cursor/skills"` | Type `/qa-agent` and select the skill |
| [Codex CLI or IDE](https://developers.openai.com/codex/skills/) | `agent_dir="$HOME/.agents/skills"` | Type `$qa-agent` or find it in `/skills` |
| [Kimi Code CLI](https://moonshotai.github.io/kimi-cli/en/customization/skills.html) | `agent_dir="$HOME/.kimi/skills"` | `/skill:qa-agent` |
| [Hermes Agent](https://hermesagent.com/docs/user-guide/features/skills) | `agent_dir="${HERMES_HOME:-$HOME/.hermes}/skills"` | `/qa-agent` or check `hermes skills list` in Terminal |
| [Claude Code](https://code.claude.com/docs/en/skills) | `agent_dir="$HOME/.claude/skills"` | `/qa-agent` |

Copy the middle column for your agent into Terminal, then run this block in the **same session**. It links Cursor and Codex to the checkout and copies the full skill for the other agents.

```bash
if [ -z "${agent_dir:-}" ] || [ ! -f skills/qa-agent/SKILL.md ]; then
  echo "Choose an agent directory above and run from the library root."
elif [ -e "$agent_dir/qa-agent" ] || [ -L "$agent_dir/qa-agent" ]; then
  echo "qa-agent already exists in $agent_dir. Inspect it before updating."
elif mkdir -p "$agent_dir"; then
  case "$agent_dir" in
    "$HOME/.cursor/skills"|"$HOME/.agents/skills")
      ln -s "$PWD/skills/qa-agent" "$agent_dir/qa-agent" ;;
    *) cp -R skills/qa-agent "$agent_dir/qa-agent" ;;
  esac
fi
```

Keep linked checkouts in place. Updating the checkout updates linked skills. For copied installs, review local changes before replacing the skill folder. For a single project, copy the whole `skills/qa-agent` folder into that project's `.cursor/skills/` for Cursor or `.agents/skills/` for Codex.

### Verify discovery

Open the project you want to test, start a fresh chat and use the invocation in the table. Append this request in the agent chat, not in Terminal.

```text
Create a CSV-only QA pack for this requirement:
EXP-7: The owner can export a saved note as a UTF-8 text file.
```

With workspace write access, expect a new folder under `qa-artifacts/` containing the Markdown report and six CSVs. Check that `matrix.csv` links EXP-7 to a test case. Add `qa-artifacts/` to the target project's `.gitignore` for private outputs.

If the skill is missing, check that `$agent_dir/qa-agent/SKILL.md` exists and that the agent can read the whole folder, including `references/`, `templates/` and `scripts/`. Restart the agent after installation. For agents running remotely, install in the environment where the agent runs.

Discovery checked on macOS with Cursor (project link), Codex (user link) and Hermes (local copy). Kimi Code CLI and Claude Code instructions follow their published guides. Full generation depends on the agent's file and command permissions.

### Windows (Cursor)

On Windows, use PowerShell with permission to create symbolic links.

```powershell
$skills = Join-Path $HOME ".cursor\skills"
New-Item -ItemType Directory -Force -Path $skills | Out-Null
New-Item -ItemType SymbolicLink -Path "$skills\qa-agent" -Target "$PWD\skills\qa-agent"
```

If the destination already exists, inspect it before replacing it. Follow the discovery check above.

## Enable Excel (optional)

CSV and Markdown work without Python. For automatic Excel export, use Python 3.10+ and openpyxl. From the library root on macOS or Linux, run

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r skills/qa-agent/scripts/requirements.txt
```

On Windows, run

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r skills\qa-agent\scripts\requirements.txt
```

For copied installs or if the agent cannot find the environment, give it the absolute path to the library’s Python executable. On macOS or Linux, run `echo "$PWD/.venv/bin/python"` from the library root to get that path. The skill never installs packages automatically.

## Try a specification

Open the library root as your workspace to use the example paths below. Point the agent at TXT, Markdown, YAML or YML files, or paste rules directly into chat. No user story or special YAML schema is required.

```text
Use qa-agent on examples/specifications/notes.txt and examples/specifications/changes.yml.
Also apply this rule to note archive:
ARCH-3: An archived note is read-only.
```

Expect two packs. Export combines rules from both files. Archive combines the YML file and the pasted rule. The [input examples](examples/specifications/README.md) also show how to try equivalent inputs individually. Inspect the [worked report](examples/specifications/story-qa-pack.md) and [Excel workbook](examples/specifications/Export-Saved-Note-QA-Pack.xlsx) for the YAML-only example.

The agent reads the documents and records each requirement with its ID, source, location and type. The matrix carries these fields into Excel. Missing IDs get local identifiers. Conflicting or vague rules receive clarification questions and blocked cases. For example, “quickly” needs a measurable target.

The Python tools validate and export completed packs. They do not parse input files or interpret API contracts. Compare the inventory with the originals to spot omissions. See [input handling](skills/qa-agent/references/input-formats.md) for details.

## Try two stories

```text
Use qa-agent on these stories.

AUTH-101 As a customer I want to reset my password by email.
AC1 A registered customer can request a link from the login page.
AC2 The link expires after 24 hours.

AUTH-102 As a customer I want to sign in after the AUTH-101 reset.
AC1 The new password signs me in.
AC2 The old password is rejected immediately.
```

Expect two folders such as qa-artifacts/AUTH-101-reset-user-password/ and qa-artifacts/AUTH-102-verify-new-password/. Each complete folder contains

- story-qa-pack.md with the basis, assumptions and dependencies
- clarifications.csv, test-conditions.csv, test-cases.csv, matrix.csv, risks.csv and estimate.csv
- A workbook such as AUTH-101-Reset-User-Password-QA-Pack.xlsx when Excel export succeeds

The agent chooses three summary words and omits the ID when none is provided. New collisions get numeric suffixes. To apply answers, identify the existing folder and clarification IDs. The agent refreshes that pack under its existing name. Counts are snapshots of the CSVs.

Ask for **CSV only** to skip Excel or **strict mode** to stop affected stories or features at open blocking questions. Other stories continue. Without file access, the agent returns the tables in chat. Review all generated assumptions, coverage and estimates before use.

## Validate or rebuild

From the library root, validate one or more folders using standard Python, or export them with the Excel environment. Replace the example paths with your folder paths. Rebuilding replaces the matching workbook, so keep edits in the CSVs.

```bash
python3 skills/qa-agent/scripts/pack.py check examples/email-password-reset-before examples/email-password-reset-after examples/specifications
.venv/bin/python skills/qa-agent/scripts/build-workbook.py examples/email-password-reset-after
```

Validation requires at least one linked test case per acceptance criterion or requirement in the report. For specifications, each matrix row must match the recorded source, location, type and summary. It checks CSV structure, technique labels, linked IDs, status and matrix consistency. A blocked case counts as planned coverage only. Review the report against the original input for omissions and check the [design choices](skills/qa-agent/references/test-design.md) for suitability. If export fails, the CSVs and report remain available. A previous workbook may be stale.

## Project

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)
