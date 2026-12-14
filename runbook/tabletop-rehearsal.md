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
# FreshCart - Incident Response Tabletop Rehearsal

## 1. Exercise Overview

- Exercise ID: TT-01
- Scenario: Suspected Unauthorized Administrative Access
- Selected playbook: PB-03
- Facilitator: Ahmad Sami
- Environment: Simulated FreshCart laboratory
- Exercise date: 2026-12-14
- Exercise start: 16:21:56 UTC
- Final response decision: 17:02:43 UTC
- Elapsed time to final decision: 40 minutes and 47 seconds
- Status: Tabletop decisions completed

## 2. Exercise Objectives

1. Validate the off-hours administrative access alert.
2. Verify UTC-to-business-local timestamp conversion.
3. Preserve original triggering log evidence.
4. Evaluate all five incident response stages.
5. Identify concrete incident response gaps.
6. Recommend improvements to the runbook.

## 3. Scenario

The FreshCart detection pipeline generated a High-severity
OFF_HOURS_ADMIN_ACCESS alert following a successful
administrative login outside authorized working hours.

The exercise evaluated whether the available evidence
could establish the legitimacy of the login and support
appropriate incident response decisions.

The intern represented the fictional Security Analyst,
Incident Lead, IT Administrator, Business Owner and
Compliance Lead roles.

## 4. Laboratory Execution Results

| Metric | Observed Result |
|---|---|
| Parsed records | 25 |
| Rejected records | 0 |
| Detection rules executed | 3 |
| Total alerts | 3 |
| High-severity alerts | 2 |
| Medium-severity alerts | 1 |
| Automated tests | 46 passed |
| Authentication evidence integrity | SHA-256 verified |
| Web access evidence integrity | SHA-256 verified |

The existing detection pipeline completed successfully.

Original simulated logs were copied into a dedicated
tabletop evidence directory. Both preserved log files
passed SHA-256 integrity verification.

## 5. Incident Evidence

| Evidence Field | Observed Value |
|---|---|
| Detection rule | OFF_HOURS_ADMIN_ACCESS |
| Alert severity | High |
| Source IP | 203.0.113.50 |
| Username | admin |
| Event timestamp in UTC | 2026-12-10 23:30:00 |
| Business-local timestamp | 2026-12-11 04:30:00 PKT |
| Authentication result | Accepted password |
| Triggering events | 1 |
| Evidence location | auth.log, line 10 |

### Exact Triggering Log Line

```text
2026-12-10T23:30:00+00:00 freshcart sshd[3001]: Accepted password for admin from 203.0.113.50 port 53001 ssh2
```

### Timestamp Validation

The event timestamp was independently converted using
the Linux date command with the Asia/Karachi timezone.

The resulting local timestamp was:

2026-12-11 04:30:00 PKT

This falls outside the assumed authorized working hours
of 08:00 inclusive to 18:00 exclusive.

## 6. Investigation Findings

All ten authentication records were reviewed.

Six earlier failed administrative login attempts
originated from 198.51.100.25.

The successful off-hours administrative login originated
from 203.0.113.50.

No failed authentication attempts from 203.0.113.50
were observed in the available authentication logs.

The available evidence does not establish a connection
between the failed-login burst and the successful
off-hours login.

The laboratory contained authentication and web access
logs only.

A search for session, sudo, maintenance and disconnect
records returned no matches in the authentication log.

The login was classified as suspected unauthorized
administrative access. Account compromise was not confirmed.

## 7. Timestamped Decision Timeline

All decision timestamps below are in UTC on 2026-12-14.

These are exercise decision times, not original
security event timestamps.

| Time | ID | Stage | Decision | Action Status |
|---|---|---|---|---|
| 16:21:56 | START | Preparation | Begin exercise and preserve evidence | Executed |
| 16:59:44 | D01 | Detect | Validate off-hours login against auth.log line 10 | Executed |
| 17:02:04 | D02 | Contain | Recommend temporary account restriction and suspicious session revocation | Simulated |
| 17:02:20 | D03 | Eradicate | Recommend credential reset, token revocation and activity investigation | Simulated |
| 17:02:31 | D04 | Recover | Recommend secure restoration and monitoring | Simulated |
| 17:02:43 | D05 | Communicate | Recommend escalation to fictional stakeholders | Simulated |

### D01 - Detect

Evidence: Authentication log line 10 and pipeline alert 3.

The successful login at 04:30 PKT was verified as
outside authorized business hours.

Decision: Treat the event as a suspected security
incident while retaining uncertainty about authorization.

### D02 - Contain

Evidence: Authentication log line 10 and missing
session lifecycle records.

Decision: Recommend temporary administrative account
restrictions and revocation of suspicious sessions
after approval.

Alternative administrative access must be verified
before disruptive containment.

Session state and containment effectiveness could
not be verified.

### D03 - Eradicate

Evidence: Successful administrative authentication
and absence of privileged activity records.

Decision: Recommend credential reset, token revocation
and investigation of privileged activity if compromise
is suspected.

The root cause remains undetermined.

### D04 - Recover

Evidence: Missing session and administrative activity
records prevent confirmation of secure system state.

Decision: Recommend restoration following identity
verification, security checks and an agreed monitoring
period of 24 hours.

Recovery was not executed or verified.

### D05 - Communicate

Evidence: High-severity alert and unresolved
authorization, session and activity questions.

Decision: Recommend immediate escalation to the
Incident Lead and coordination with the IT Administrator,
Business Owner and Compliance Lead.

No real stakeholder notifications were sent.

## 8. What Worked

- The detection pipeline reproduced all three alerts.
- All 25 simulated records were parsed successfully.
- The off-hours alert retained its exact triggering log line.
- Independent timezone conversion confirmed the alert.
- Both preserved log files passed integrity verification.
- All 46 automated tests passed.
- All five response decisions were recorded with timestamps.
- The runbook supported a structured investigation.

## 9. What Failed or Could Not Be Verified

- Maintenance authorization could not be established.
- Administrative activity after login could not be determined.
- Session state and termination could not be verified.
- Account compromise and root cause remained unconfirmed.
- Containment and recovery effectiveness could not be tested
  against actual production systems.

The elapsed time from exercise start to D01 was
37 minutes and 48 seconds.

This exceeded the proposed 15-minute initial review
target when measured from exercise start.

However, the measurement includes laboratory preparation
and exercise activity. Alert receipt was not separately
timestamped, so this is not a verified SLA violation.

## 10. Identified Gaps

| Gap ID | Finding | Proposed Priority |
|---|---|---|
| GAP-01 | Missing maintenance authorization evidence | High |
| GAP-02 | Missing privileged activity logs | High |
| GAP-03 | Missing session lifecycle records | High |
| GAP-04 | Initial review timing measurement limitation | Medium |

Detailed findings, impacts and recommended corrective
actions are recorded in the Gap Register.

- [Gap Register](gap-register.md)
- [Change Log](change-log.md)

## 11. Exercise Outcome

The tabletop exercise successfully demonstrated alert
validation, evidence preservation, structured investigation
and timestamped incident response decision-making.

Four improvement areas were identified.

The exercise does not establish that production containment,
eradication or recovery controls are operational.

The simulated incident remains unresolved because the
available evidence cannot establish authorization,
root cause or secure recovery.

## 12. Supporting Evidence

- [Preserved Authentication Logs](../evidence/tabletop/auth.log)
- [Preserved Web Access Logs](../evidence/tabletop/access.log)
- [Tabletop Pipeline Output](../evidence/tabletop/pipeline-output.txt)
- [SHA-256 Evidence Hashes](../evidence/tabletop/source-hashes.sha256)
- [Timestamped Exercise Timeline](../evidence/tabletop/exercise-timeline.txt)
- [Automated Test Results](../evidence/test-results.txt)
- [Selected Playbook](unauthorized-admin-access.md)

## 13. Exercise Boundaries

All systems, accounts, IP addresses and log records
are simulated.

Only laboratory detection, evidence preservation,
integrity verification and investigation were executed.

Containment, eradication, recovery and stakeholder
communications were evaluated as simulated decisions.

No real accounts, networks or production systems
were accessed or modified.

## 14. Document Control

- Version: 1.1
- Author: Ahmad Sami
- Prepared: 2026-12-13
- Updated: 2026-12-14
- Status: Tabletop completed, runbook improvements pending

## 12. Document Control

- Version: 1.0
- Author: Ahmad Sami
- Prepared: 2026-12-13
- Status: Tabletop completed; corrective procedures documented
