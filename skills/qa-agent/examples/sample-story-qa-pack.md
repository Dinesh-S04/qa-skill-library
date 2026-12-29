# Example output (abbreviated)

**Story:** Password reset  
**Slug:** `email-password-reset`  
**Pack name:** `Email-Password-Reset`

## Executive summary

| Metric | Count |
|--------|------:|
| Blocking clarifications | 1 |
| Non-blocking clarifications | 1 |
| Test cases — READY | 6 |
| Test cases — BLOCKED | 2 |

**Verdict:** Design is partial. Resolve CL-001 (rate limiting) before security-related execution. CL-002 can proceed with documented assumption on email provider SLA.

## Clarifications (sample rows)

| ID | Severity | Question |
|----|----------|----------|
| CL-001 | Blocking | Is there a max number of reset requests per hour per account? |
| CL-002 | Non-blocking | Is “5 minutes” measured at p95 or worst case? Assumption: p95. |

## Test case sample

| ID | Title | Technique | Status |
|----|-------|-----------|--------|
| TC-003 | Reset link at exactly 24h boundary | 3-value BVA | READY |
| TC-007 | Brute-force reset requests | Error guessing | BLOCKED (CL-001) |

See a full run by executing qa-agent on a real story in your project.
