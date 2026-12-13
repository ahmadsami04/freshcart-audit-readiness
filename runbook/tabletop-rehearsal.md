# FreshCart - Incident Response Tabletop Rehearsal

## 1. Exercise Overview

- Exercise ID: TT-01
- Scenario: Suspected Unauthorized Administrative Access
- Selected playbook: PB-03
- Facilitator: Ahmad Sami
- Environment: Simulated FreshCart laboratory
- Planned exercise date: 2026-12-14
- Status: Planned, not yet executed

## 2. Exercise Objectives

1. Validate the off-hours administrative access alert.
2. Verify UTC-to-business-local timestamp conversion.
3. Preserve the original triggering log evidence.
4. Evaluate the incident response decision process.
5. Assess containment, eradication and recovery procedures.
6. Identify at least three concrete response gaps.
7. Improve the runbook based on observed findings.

## 3. Scenario

The FreshCart detection pipeline generates a High-severity
OFF_HOURS_ADMIN_ACCESS alert following a successful
administrative login outside authorized business hours.

The Security Analyst must investigate the alert,
determine whether the available evidence supports
suspected unauthorized access, and recommend an
appropriate response.

The legitimacy of the login must not be assumed
before investigation.

## 4. Exercise Participants

The intern represents the following fictional roles:

- Security Analyst
- Incident Lead
- IT Administrator
- Business Owner
- Compliance Lead

All decisions and communications are simulated.

## 5. Required Evidence

- [Authentication Logs](../logs/auth.log)
- [Pipeline Output](../evidence/pipeline-output.txt)
- [Detection Rules](../scripts/detection_rules.py)
- [Automated Tests](../evidence/test-results.txt)
- [Selected Playbook](unauthorized-admin-access.md)

## 6. Exercise Procedure

1. Record the exercise start time in UTC.
2. Preserve the original simulated evidence.
3. Calculate SHA-256 hashes of the evidence files.
4. Execute the existing detection pipeline.
5. Locate the OFF_HOURS_ADMIN_ACCESS alert.
6. Identify the exact triggering authentication log line.
7. Verify the timestamp and business-local time.
8. Investigate the available supporting evidence.
9. Evaluate each incident response stage.
10. Record decisions, timestamps and justifications.
11. Identify gaps encountered during the exercise.
12. Update the runbook and document the changes.

## 7. Incident Evidence

To be populated during the exercise.

| Evidence Field | Observed Value |
|---|---|
| Detection rule | Pending |
| Alert severity | Pending |
| Source IP | Pending |
| Username | Pending |
| Event timestamp in UTC | Pending |
| Business-local timestamp | Pending |
| Authentication result | Pending |
| Exact triggering log line | Pending |

## 8. Decision Timeline

To be completed using actual exercise timestamps.

| Decision Time (UTC) | Stage | Evidence Reference | Decision | Rationale | Action Status |
|---|---|---|---|---|---|
| Pending | Detect | Pending | Pending | Pending | Not executed |
| Pending | Contain | Pending | Pending | Pending | Not executed |
| Pending | Eradicate | Pending | Pending | Pending | Not executed |
| Pending | Recover | Pending | Pending | Pending | Not executed |
| Pending | Communicate | Pending | Pending | Pending | Not executed |

Event timestamps and exercise decision timestamps
must be recorded separately.

## 9. Exercise Findings

### What Worked

Pending exercise execution.

### What Failed or Could Not Be Verified

Pending exercise execution.

### Identified Gaps

Pending exercise execution.

Findings will be recorded in the
[Gap Register](gap-register.md).

## 10. Success Criteria

- The alert is reproduced using the simulated pipeline.
- Exact triggering evidence is preserved.
- Timestamp conversion is verified.
- Decisions are documented with timestamps and rationale.
- All five response stages are evaluated.
- At least three concrete gaps are documented.
- Runbook improvements are recorded and traceable.

## 11. Exercise Boundaries

No real accounts, networks or production systems
will be accessed or modified.

Laboratory actions actually performed will be
distinguished from hypothetical response actions.

No recovery or containment outcome will be claimed
without supporting evidence.

## 12. Document Control

- Version: 1.0
- Author: Ahmad Sami
- Prepared: 2026-12-13
- Status: Awaiting tabletop execution
