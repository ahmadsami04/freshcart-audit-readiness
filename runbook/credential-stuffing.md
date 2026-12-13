# Playbook 01 - Suspected Credential Stuffing

## 1. Incident Overview

- Incident ID: PB-01
- Detection rule: FAILED_LOGIN_BURST
- Initial severity: High
- Response owner: Security Analyst
- Escalation owner: Incident Lead
- Environment: Simulated FreshCart laboratory

Credential stuffing involves attempts to access accounts
using previously compromised credentials.

Repeated authentication failures may indicate credential
stuffing, brute-force activity or legitimate user errors.
Additional investigation is required to distinguish them.

## 2. Detect

### Detection Criteria

The FreshCart pipeline generates an alert when five or more
failed authentication attempts originate from the same
source IP within a five-minute window.

### Investigation Procedure

1. Review the FAILED_LOGIN_BURST alert.
2. Record the source IP, event count and alert timestamp.
3. Preserve the exact triggering authentication log lines.
4. Identify the usernames targeted by the attempts.
5. Check for successful authentication from the same IP.
6. Determine whether privileged accounts are involved.
7. Consider legitimate explanations, including shared NAT,
   user mistakes and automated service authentication.

### Decision Criteria

- Confirm suspicious activity when the observed pattern
  cannot be reasonably explained by legitimate behavior.
- Escalate immediately if evidence suggests successful
  unauthorized authentication or privileged account access.
- Record uncertainty when the available logs cannot
  establish whether credentials were compromised.

## 3. Contain

Proposed production response actions:

1. Notify the Incident Lead.
2. Apply temporary authentication rate limits.
3. Consider temporary source IP restrictions after
   assessing shared NAT and business impact.
4. Revoke suspicious active sessions where identified.
5. Restrict affected accounts if compromise is suspected.
6. Preserve evidence before making disruptive changes.

Avoid permanently blocking an IP address solely because
the detection threshold has been exceeded.

All containment actions require appropriate authorization.

## 4. Eradicate

1. Identify accounts with evidence of compromise.
2. Reset compromised credentials through an approved
   account recovery process.
3. Revoke affected authentication tokens and sessions.
4. Review authentication policies and access permissions.
5. Enable or strengthen multifactor authentication.
6. Investigate unauthorized account or privilege changes.
7. Address confirmed weaknesses in authentication controls.

Do not assume credential theft has occurred without
supporting evidence.

## 5. Recover

1. Confirm affected accounts are secured.
2. Restore legitimate access following identity verification.
3. Remove temporary restrictions when approved.
4. Verify authentication and monitoring services operate
   correctly.
5. Monitor affected accounts for recurring suspicious
   activity for a proposed 24-hour observation period.
6. Obtain Incident Lead approval before closure.

### Recovery Criteria

- Identified compromised credentials have been addressed.
- Suspicious sessions have been revoked where applicable.
- Legitimate users can authenticate successfully.
- Monitoring remains operational.
- No unexplained recurrence is observed during the
  agreed monitoring period.

## 6. Communicate

| Stakeholder | Communication |
|---|---|
| Security Analyst | Record findings and preserve evidence |
| Incident Lead | Escalate within the proposed 30-minute target |
| IT Administrator | Coordinate approved containment actions |
| Business Owner | Report account and operational impact |
| Compliance Lead | Assess reporting obligations if required |

The proposed initial review target is 15 minutes.

External notifications require authorization and an
assessment of actual incident impact and applicable
legal or contractual obligations.

## 7. Evidence Requirements

- Original authentication log records.
- FAILED_LOGIN_BURST alert output.
- Exact triggering log lines.
- Source IP and targeted usernames.
- UTC event timestamps.
- Investigation findings and decision timestamps.
- Containment approvals and action records.
- Recovery verification and closure decision.

Supporting laboratory evidence:

- [Authentication Logs](../logs/auth.log)
- [Pipeline Output](../evidence/pipeline-output.txt)
- [Detection Rules](../scripts/detection_rules.py)
- [Automated Tests](../evidence/test-results.txt)

## 8. Known Limitations

- Shared NAT may produce false-positive alerts.
- Distributed attempts may evade per-IP thresholds.
- Failed authentication does not prove credential theft.
- The simulated logs cannot establish real account
  compromise or business impact.
- Production thresholds require validation against
  representative authentication traffic.

## 9. Laboratory Execution Boundary

Detection and evidence collection can be performed using
the existing simulated FreshCart pipeline.

Account restrictions, password resets, session revocation,
network blocking and stakeholder notifications are proposed
response actions only.

No real accounts, networks or production systems are
affected during this exercise.

## 10. Document Control

- Version: 1.0
- Author: Ahmad Sami
- Date: 2026-12-13
- Status: Initial draft, pending validation
