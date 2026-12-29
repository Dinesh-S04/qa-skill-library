# Story QA Pack — Email password reset

**Slug:** `email-password-reset`  
**Pack name:** `Email-Password-Reset`  
**Generated:** 2026-12-17  
**Skill:** [qa-agent](../../skills/qa-agent/SKILL.md)

## Executive summary

| Metric | Count |
|---|---:|
| Blocking clarifications | 6 |
| Non-blocking clarifications | 0 |
| Test conditions | 16 |
| Test cases — READY | 3 |
| Test cases — ASSUMPTION | 0 |
| Test cases — BLOCKED | 13 |

**Verdict:** Core workflow checks can be specified from the story. Timing, password rules, errors and link lifecycle need clarification. READY means the expected result is defined, not that the application has been explored or the test executed. No implementation, environment, mailbox or test framework was supplied. Nothing has been executed against an application.

**Artifact files:**

- [Clarifications](clarifications.csv)
- [Test conditions](test-conditions.csv)
- [Test cases](test-cases.csv)
- [Traceability matrix](matrix.csv)
- [Risks](risks.csv)
- [Estimate](estimate.csv)

## Test basis

### User story

As a registered user, I want to reset my password via email, so that I can sign in if I forgot my password.

### Acceptance criteria

1. **AC-001:** The user can request a reset link from the login page.
2. **AC-002:** A reset email is sent within 5 minutes.
3. **AC-003:** The reset link expires after 24 hours.
4. **AC-004:** After reset, the user can log in with the new password.

### Context

SDLC, application platform, implementation, test environment, framework and integrations were not provided. No contextual default is adopted. System-level manual designs describe observable behavior without prescribing internal APIs or UI labels. A registered test account, mailbox access and application access are execution prerequisites, not claims about available resources. Controlled time or aged links would be needed for efficient expiry tests; actual clock precision is unknown.

Scope is this story and its clarification-dependent negative paths. Implementation, runnable test code, device testing, execution, broader security testing and regression are not included. ARTEMIS exploration is required before any later mobile test-code authoring; no mobile platform is established here.

Static review: the role, goal and benefit are clear (Valuable). Four rule-oriented AC define a bounded core workflow. Independence, iteration fit and delivery estimate cannot be assessed from the supplied context. Negotiability requires stakeholder conversation. Testability is partial: timing oracles and negative rules are missing. No contradictory AC were found. Readiness is incomplete for the affected cases, rather than a claimed failure against an unstated team Definition of Ready.

## Design review

All four criteria have planned cases. TC-001 and TC-003 follow the request and login states. TC-002 checks email contents. TC-004 through TC-009 probe both timing limits at one-second intervals. TC-012 through TC-014 separate input and token classes. TC-015 and TC-016 target likely mistakes in token reuse and replacement.

AC-003 has no ready case. TC-002 checks link presence only, so the AC-002 timing rule also remains blocked. CL-003 prevents a definitive password decision table. Confirm the end-to-end acceptance example with the product owner before relying on it.

No code or control-flow model was supplied for statement or branch testing. For a future 15-minute exploratory session on AC-003, request two links and vary their delivery and opening order. Record timestamps and accepted tokens. Stop at the time limit or when a repeatable unexpected reset occurs. No session has run.

## Clarifications

Full details: [clarifications.csv](clarifications.csv). All remain open; no answer or business rule has been inferred.

| ID | Question |
|---|---|
| CL-001 | Does sent mean dispatch or receipt; what starts the timer; is exactly five minutes included? |
| CL-002 | What starts link lifetime; is the link invalid at exactly 24 hours? |
| CL-003 | What password validation and current-password reuse rules apply? |
| CL-004 | Must the previous password stop working immediately? |
| CL-005 | What outcomes apply to unregistered/invalid emails and invalid/expired links? |
| CL-006 | Can used links be reused; what happens to earlier links after another request? |

The six rows split the earlier four question groups for clearer dependency tracking and add the related multiple-request lifecycle question. They do not introduce agreed requirements.

## Test conditions

Full table: [test-conditions.csv](test-conditions.csv). Each condition maps to a case and AC. H prioritizes direct recovery-path confirmation; M defers unresolved cases until their rules are agreed, without downgrading the associated product risk.

## Test cases

Full table: [test-cases.csv](test-cases.csv). Positive checks appear first, followed by timing/expiry boundaries and clarification-dependent negative and lifecycle checks.

TC-001 checks request initiation from login; TC-002 checks email link content without judging delivery time; TC-003 checks new-password login with a successfully completed reset as a precondition. TC-003 alone does not demonstrate the whole reset journey; link-use and password-submission designs must be completed after clarification.

**Execution note:** Do not run BLOCKED cases until all linked clarifications are resolved. Their steps are design placeholders, not complete executable procedures. READY cases also require actual application/test-data access. No passing or failing results are claimed.

Technique rationale: equivalence partitioning separates input and link classes; three-value boundary analysis targets five-minute and 24-hour comparisons; state transitions cover request, reset, sign-in and link lifecycle. One-second boundary samples are proposed test data only and must be aligned with actual clock precision. Error guessing adds used-link and repeated-request checks. No decision table is added because combined business rules have not been defined.

Checklist review covers request access, email content, sign-in, validation, expiry and token lifecycle. Accessibility, audit logs, rate limits and broader security criteria have no supplied acceptance basis and are not assigned invented pass/fail requirements.

## Traceability matrix

Full table: [matrix.csv](matrix.csv). All four AC and all 16 cases are mapped, including blocked coverage. Partial automation candidacy means potential automation requires interface/access assessment; it is not verified capability.

## Risks

Full table: [risks.csv](risks.csv). Scores are provisional QA judgments, not measured defect probabilities: likelihood and impact use 1–3; level is H for a product of 6–9, M for 3–4, L for 1–2. Resolve rules before treating proposed mitigations as executable checks.

## Estimate

Full table: [estimate.csv](estimate.csv). Static review and design have provisional planning ranges totaling 2–4 hours, with low confidence. This is not actual time spent or a total QA delivery estimate. Execution, automation and regression remain unestimated because access, tooling and scope are unknown. Waiting for clarification and a real 24-hour expiry window are excluded from these effort ranges. No software dependencies were installed; the optional workbook was not generated.

## Basis defects

Ambiguous timing definitions and missing password/error/lifecycle rules are logged as CL-001–CL-006. These are gaps in the test basis, not observed software defects.

## Assumptions log

No business or SDLC assumptions adopted. Zero ASSUMPTION cases. Proposed measurement samples and provisional risk/effort judgments are explicitly identified above; they do not establish product requirements.
