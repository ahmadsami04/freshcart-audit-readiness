# Playbook 03 - Suspected Unauthorized Admin Access

## 1. Incident Overview

- Incident ID: PB-03
- Detection rule: OFF_HOURS_ADMIN_ACCESS
- Initial severity: High
- Response owner: Security Analyst
- Escalation owner: Incident Lead
- Environment: Simulated FreshCart laboratory

Unauthorized administrative access may expose sensitive
information, privileged functions and critical business
systems to misuse.

Successful administrative authentication outside authorized
working hours requires investigation but does not independently
prove that an account has been compromised.

## 2. Detect

### Detection Criteria

The FreshCart pipeline generates an alert when:

- The event is an authentication event.
- The username is admin, compared case-insensitively.
- The authentication result is accepted.
- The login occurs outside authorized business hours.

The assumed business timezone is Asia/Karachi.

Authorized working hours are 08:00 inclusive to 18:00
exclusive in local business time.

The pipeline converts UTC timestamps to business-local
time before evaluating the working-hour restriction.

### Investigation Procedure

1. Review the OFF_HOURS_ADMIN_ACCESS alert.
2. Record the source IP, username and alert timestamp.
3. Preserve the exact triggering authentication log line.
4. Verify the UTC-to-business-time conversion.
5. Check for approved maintenance or emergency access.
6. Review preceding failed authentication attempts.
7. Check available session and administrative activity logs.
8. Determine whether the account owner can confirm
   the legitimacy of the access through a trusted channel.

### Decision Criteria

- Classify verified and approved maintenance access
  as legitimate activity.
- Treat unexplained off-hours administrative access
  as a suspected security incident.
- Escalate immediately if additional evidence indicates
  unauthorized privileged activity.
- Record missing evidence and unresolved uncertainty.

A successful login proves authentication was accepted,
not that the person using the account was authorized.

## 3. Contain

Proposed production response actions:

1. Notify the Incident Lead immediately.
2. Preserve relevant authentication and activity logs.
3. Identify and assess active privileged sessions.
4. Revoke suspicious sessions where identified.
5. Temporarily restrict the affected administrative
   account when justified and authorized.
6. Consider temporary source IP restrictions.
7. Ensure an approved alternative administrative access
   method remains available for essential operations.
8. Document containment approvals and business impact.

Avoid disabling essential administrative access without
considering operational continuity.

All containment actions require appropriate authorization.

## 4. Eradicate

1. Investigate the suspected cause of unauthorized access.
2. Reset affected credentials if compromise is suspected
   or confirmed.
3. Revoke affected authentication tokens and sessions.
4. Review administrative privileges and account ownership.
5. Investigate unauthorized configuration or account changes.
6. Remove unauthorized access mechanisms if discovered.
7. Strengthen multifactor authentication and privileged
   access management where appropriate.
8. Address confirmed weaknesses in access controls.

Do not claim that malware, credential theft or unauthorized
configuration changes occurred without supporting evidence.

## 5. Recover

1. Confirm the affected account is secured.
2. Verify administrative privileges against approved
   access requirements.
3. Restore legitimate administrative access following
   identity verification and authorization.
4. Validate affected system configurations where possible.
5. Confirm authentication logging and detection remain
   operational.
6. Monitor privileged activity for a proposed 24-hour
   observation period.
7. Obtain Incident Lead approval before closure.

### Recovery Criteria

- Identified unauthorized access has been contained.
- Confirmed security weaknesses have been addressed.
- Legitimate administrative access is available.
- Monitoring and logging remain operational.
- No unexplained recurrence is observed during the
  agreed monitoring period.
- Unresolved risks and evidence limitations are documented.

## 6. Communicate

| Stakeholder | Communication |
|---|---|
| Security Analyst | Validate alert and preserve evidence |
| Incident Lead | Coordinate response and escalation |
| IT Administrator | Implement approved access restrictions |
| Business Owner | Assess operational and business impact |
| Compliance Lead | Assess potential reporting obligations |

The proposed initial review target is 15 minutes,
with escalation to the Incident Lead within 30 minutes.

Suspected active privileged compromise requires immediate
escalation without waiting for these target times.

External notifications require authorization and an
assessment of actual incident impact and applicable
legal or contractual obligations.

## 7. Evidence Requirements

- Original authentication log records.
- OFF_HOURS_ADMIN_ACCESS alert output.
- Exact triggering authentication log line.
- Source IP and administrative username.
- Original UTC timestamp.
- Converted business-local timestamp.
- Maintenance authorization records, if available.
- Investigation findings and decision timestamps.
- Containment approvals and action records.
- Recovery verification and closure decision.

Supporting laboratory evidence:

- [Authentication Logs](../logs/auth.log)
- [Pipeline Output](../evidence/pipeline-output.txt)
- [Detection Rules](../scripts/detection_rules.py)
- [Automated Tests](../evidence/test-results.txt)

## 8. Known Limitations

- The business timezone is an assumption requiring
  client confirmation.
- Legitimate emergency maintenance may trigger alerts.
- The rule identifies the username admin but does not
  establish the privileges of other user accounts.
- Unauthorized access during normal working hours may
  not be detected by this rule.
- Authentication logs alone cannot establish what
  actions occurred after a successful login.
- The simulated environment cannot verify actual
  production account compromise or business impact.

## 9. Laboratory Execution Boundary

Detection, timestamp conversion, evidence collection and
alert validation can be performed using the existing
simulated FreshCart pipeline.

Account restrictions, credential resets, session revocation,
configuration recovery and stakeholder notifications are
proposed response actions only.

No real accounts, networks or production systems are
affected during this exercise.

## 10. Document Control

- Version: 1.0
- Author: Ahmad Sami
- Date: 2026-12-13
- Status: Initial draft, pending tabletop validation
