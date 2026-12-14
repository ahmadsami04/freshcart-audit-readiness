# FreshCart - Incident Response Gap Register

## 1. Purpose

This register documents weaknesses identified during
tabletop exercise TT-01 on 14 December 2026.

Findings are based on the generated laboratory logs,
pipeline output and timestamped response decisions.

## 2. Risk Classification

| Priority | Description |
|---|---|
| High | Significant weakness affecting incident response or security |
| Medium | Weakness reducing response effectiveness or reliability |
| Low | Minor procedural or documentation improvement |

## 3. Gap Summary

| Gap ID | Finding | Priority | Owner | Status |
|---|---|---|---|---|
| GAP-01 | Missing maintenance authorization evidence | High | Incident Lead | Documented |
| GAP-02 | Missing privileged activity logs | High | IT Administrator | Documented |
| GAP-03 | Missing session lifecycle records | High | IT Administrator | Documented |
| GAP-04 | Initial review timing measurement limitation | Medium | Security Analyst | Documented |

## 4. Detailed Findings

### GAP-01 - Missing Maintenance Authorization Evidence

Observed evidence:

- Authentication log line 10 records successful
  administrative access at 04:30 PKT.
- No maintenance authorization records were available
  in the laboratory.
- The legitimacy of the login could not be established.

Impact:

Legitimate maintenance may be incorrectly classified
as unauthorized access, or suspicious activity may
remain unresolved.

Recommended improvement:

- Introduce an approved maintenance authorization register.
- Require a change ticket or emergency access reference.
- Document an escalation procedure when authorization
  cannot be verified.

Related decision: D01.

### GAP-02 - Missing Privileged Activity Logs

Observed evidence:

- The laboratory contains authentication and web access logs.
- Searching authentication records for privileged command
  activity returned no matches.
- Administrative actions after login could not be established.

Impact:

Investigators cannot determine whether sensitive information,
configuration settings or privileged functions were accessed.

Recommended improvement:

- Collect privileged command and administrative audit logs.
- Correlate administrative activity with authentication events.
- Document an alternative investigation procedure when
  activity logs are unavailable.

Related decision: D03.

### GAP-03 - Missing Session Lifecycle Records

Observed evidence:

- The authentication log confirms successful login.
- No session lifecycle or termination records were found.
- The current session state could not be verified.

Impact:

Investigators cannot determine whether suspicious access
remains active or verify that session revocation succeeded.

Recommended improvement:

- Collect session identifiers, start and termination events.
- Require session revocation verification during containment.
- Document unresolved session state as a containment limitation.

Related decisions: D02 and D04.

### GAP-04 - Initial Review Timing

Observed evidence:

- Exercise started at 16:21:56 UTC.
- Detection decision D01 was recorded at 16:59:44 UTC.
- Elapsed exercise time was 37 minutes and 48 seconds.
- The proposed initial review target was 15 minutes.

Impact:

Delayed validation may increase exposure during a
real security incident.

Recommended improvement:

- Record alert receipt and investigation start separately.
- Introduce a standardized initial triage checklist.
- Record reasons for delays and interruptions.
- Reassess response timing during future exercises.

This measurement includes laboratory preparation and
exercise activity. It is not a verified production
incident response time or SLA violation.

Related decision: D01.

## 5. Resolution Tracking

| Status | Description |
|---|---|
| Open | Identified but not addressed |
| In Progress | Corrective action being developed |
| Documented | Runbook improvement implemented |
| Verified | Improvement checked against available evidence |
| Deferred | Requires capabilities outside laboratory scope |

Documentation improvements do not establish that
production security controls have been implemented.

Technical implementation of additional logging and
authorization systems remains outside the current
laboratory scope.

### Corrective Action Traceability

| Gap ID | Updated Playbook Section | Remaining Limitation |
|---|---|---|
| GAP-01 | Section 10.1 | Maintenance authorization system not implemented |
| GAP-02 | Section 10.2 | Additional privileged activity logging unavailable |
| GAP-03 | Section 10.3 | Session management and termination verification unavailable |
| GAP-04 | Section 10.4 | Improved timing procedure requires another rehearsal |

All four gaps have been addressed through documented
procedural improvements in playbook PB-03 version 1.1.

Technical remediation and operational effectiveness
remain unverified.

- [Updated Playbook](unauthorized-admin-access.md)

## 6. Supporting Evidence

- [Preserved Authentication Logs](../evidence/tabletop/auth.log)
- [Preserved Web Access Logs](../evidence/tabletop/access.log)
- [Pipeline Output](../evidence/tabletop/pipeline-output.txt)
- [Evidence Hashes](../evidence/tabletop/source-hashes.sha256)
- [Timestamped Decision Timeline](../evidence/tabletop/exercise-timeline.txt)
- [Tabletop Rehearsal](tabletop-rehearsal.md)
- [Unauthorized Admin Access Playbook](unauthorized-admin-access.md)
- [Change Log](change-log.md)

## 7. Document Control

- Version: 1.1
- Author: Ahmad Sami
- Date: 2026-12-14
- Status: Corrective procedures documented; technical remediation pending
