# Story QA Pack — Email password reset (Act 2 — PO answers applied)

**Slug:** `email-password-reset`  
**Pack name:** `Email-Password-Reset`  
**Generated:** 2026-12-17 (updated after fictional PO resolution)  
**Skill:** [qa-agent](../../skills/qa-agent/SKILL.md)

## Executive summary

| Metric | Count |
|--------|------:|
| Blocking clarifications (open) | 0 |
| Clarifications resolved | 6 |
| Test conditions | 17 |
| Test cases — READY | 17 |
| Test cases — ASSUMPTION | 0 |
| Test cases — BLOCKED | 0 |

**Verdict:** Fictional product-owner answers for CL-001–CL-006 are recorded. All designed cases are **READY** for execution once a test environment, mailbox, and token/time controls exist. This pack is **demo act 2**; act 1 snapshot (13 blocked cases) is in [examples/email-password-reset-before](../../examples/email-password-reset-before/).

**Artifact files:**

- [Clarifications](clarifications.csv)
- [Test conditions](test-conditions.csv)
- [Test cases](test-cases.csv)
- [Traceability matrix](matrix.csv)
- [Risks](risks.csv)
- [Estimate](estimate.csv)
- [Email-Password-Reset-QA-Pack.xlsx](Email-Password-Reset-QA-Pack.xlsx) — multi-sheet workbook (after running build script)

## Demo: act 1 → act 2

| Act | Location | What to show |
|-----|----------|----------------|
| **1** | `examples/email-password-reset-before/` | Six blocking clarifications; 3 READY / 13 BLOCKED |
| **2** | `examples/email-password-reset-after/` (this folder) | All CL resolved; **TC-017** added for reset-via-link; 17 READY |

## Fictional PO answers (summary)

- **CL-001:** Provider accept within **300s inclusive** of form success.  
- **CL-002:** Valid while elapsed **&lt; 86400s** from send; **≥ 86400s** expired.  
- **CL-003:** 12+ chars, upper/lower/digit; no current-password reuse.  
- **CL-004:** Old password rejected immediately after reset.  
- **CL-005:** Generic success for unknown email; validation for bad input; fixed invalid/expired messages.  
- **CL-006:** One-time links; new request invalidates prior links.

Full text in `clarifications.csv` **Notes** column.

## Test basis

### User story

As a registered user, I want to reset my password via email, so that I can sign in if I forgot my password.

### Acceptance criteria

1. **AC-001:** The user can request a reset link from the login page.  
2. **AC-002:** A reset email is sent within 5 minutes.  
3. **AC-003:** The reset link expires after 24 hours.  
4. **AC-004:** After reset, the user can log in with the new password.

## Design review

All four criteria have planned cases. TC-001 and TC-003 follow the request and login states. TC-002 checks email contents. TC-004 through TC-009 probe both timing limits at one-second intervals. TC-012 through TC-014 separate input and token classes. TC-015 and TC-016 target likely mistakes in token reuse and replacement.

Every criterion has at least one ready case. TC-017 is a proposed acceptance example. Given a valid unused link, when the customer submits a compliant new password, the reset succeeds and TC-003 checks sign-in.

TC-010 uses representative password classes and checks lengths 11, 12 and 13. Each row isolates a decision. Where multiple rules fail, the policy still rejects the candidate.

| Samples | At least 12 characters | Required classes | Different from current | Result |
|---|---|---|---|---|
| A | No | Yes | Yes | Reject |
| B, C | Yes | Yes | Yes | Accept |
| D, E, F | Yes | No | Yes | Reject |
| G | Yes | Yes | No | Reject |

No code or control-flow model was supplied for statement or branch testing. For a future 15-minute exploratory session on AC-003, request two links and vary their delivery and opening order. Record timestamps and accepted tokens. Stop at the time limit or when a repeatable unexpected reset occurs. No session has run.

## New coverage in act 2

**TC-017** — Complete password reset via link (bridges TC-002 and TC-003). **TC-003** should run after TC-017 or an equivalent successful reset.

## Execution note

No tests were executed against a live application. Timing and expiry cases need observable timestamps or test hooks.

## Excel workbook

From repo root:

```bash
.venv/bin/python skills/qa-agent/scripts/build-workbook.py examples/email-password-reset-after
```
