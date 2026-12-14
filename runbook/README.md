# FreshCart Grocers - Incident Response Runbook

## 1. Purpose

This runbook defines a structured incident response process
for FreshCart Grocers, a fictional organic grocery chain
preparing for ISO 27001 certification.

It builds on the automated detection pipeline developed
in Task 1 and provides actionable procedures for investigating,
containing, resolving and documenting security incidents.

## 2. Scope

All incidents, systems, accounts, IP addresses and log records
used in this project are simulated.

Response actions affecting production systems are hypothetical
and must not be represented as actions actually performed.

## 3. Incident Playbooks

| Incident | Detection Rule | Severity |
|---|---|---|
| Credential stuffing | FAILED_LOGIN_BURST | High |
| Web scanning | HTTP_404_SCANNING | Medium |
| Unauthorized admin access | OFF_HOURS_ADMIN_ACCESS | High |

Detection alerts indicate suspicious activity requiring
investigation. An alert alone does not establish that
an actual compromise has occurred.

## 4. Incident Response Lifecycle

Each playbook follows five stages:

1. Detect: Identify, validate and investigate the alert.
2. Contain: Limit potential damage and further exposure.
3. Eradicate: Remove the identified cause of the incident.
4. Recover: Restore secure operations and monitor activity.
5. Communicate: Notify stakeholders and document decisions.

Communication and evidence preservation continue throughout
the incident response lifecycle.

## 5. Roles and Responsibilities

| Role | Responsibility |
|---|---|
| Security Analyst | Validate alerts and collect evidence |
| Incident Lead | Coordinate response and approve decisions |
| IT Administrator | Implement approved technical actions |
| Business Owner | Assess operational impact |
| Compliance Lead | Review reporting and audit obligations |

These roles are fictional and are represented by the
intern during the tabletop exercise.

## 6. Escalation Targets

| Severity | Initial Review | Escalation Target |
|---|---|---|
| High | Within 15 minutes | Incident Lead within 30 minutes |
| Medium | Within 30 minutes | Incident Lead within 60 minutes |

These are proposed exercise targets, not verified
production service-level agreements.

## 7. Evidence Handling

- Preserve original simulated log files.
- Record the detection rule, severity and source IP.
- Retain exact triggering log lines.
- Record event timestamps in UTC.
- Record business-local time where relevant.
- Document each response decision and its justification.
- Calculate SHA-256 hashes of preserved evidence files.
- Distinguish observed evidence from assumptions.
- Distinguish executed laboratory actions from proposed
  production response actions.

## 8. Business Timezone

The assumed FreshCart business timezone is Asia/Karachi.

Authorized administrative working hours are 08:00 inclusive
to 18:00 exclusive in local business time.

The detection pipeline normalizes timestamps to UTC and
converts them to business-local time for off-hours evaluation.

This timezone assumption requires client confirmation
before production deployment.

## 9. Runbook Documents

- [Credential Stuffing Playbook](credential-stuffing.md)
- [Web Scanning Playbook](web-scanning.md)
- [Unauthorized Admin Access Playbook](unauthorized-admin-access.md)
- [Tabletop Rehearsal](tabletop-rehearsal.md)
- [Gap Register](gap-register.md)
- [Change Log](change-log.md)

## 10. Supporting Evidence

- [Pipeline Output](../evidence/pipeline-output.txt)
- [Automated Test Results](../evidence/test-results.txt)
- [Authentication Logs](../logs/auth.log)
- [Web Access Logs](../logs/access.log)
- [Main Project README](../README.md)

## 11. Document Control

- Version: 1.1
- Author: Ahmad Sami
- Created: 2026-12-13
- Updated: 2026-12-14
- Status: Updated following tabletop exercise TT-01
- Classification: Simulated laboratory documentation

The unauthorized administrative access playbook was
rehearsed and updated following four documented findings.

The credential stuffing and web scanning playbooks
remain initial drafts and were not individually rehearsed.
