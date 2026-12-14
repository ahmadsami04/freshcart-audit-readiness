# FreshCart - Incident Response Runbook Change Log

## 1. Purpose

This document records changes to the FreshCart
incident response runbook and provides traceability
between tabletop findings and corrective improvements.

## 2. Version History

| Version | Date | Author | Description |
|---|---|---|---|
| 1.0 | 2026-12-13 | Ahmad Sami | Initial framework, three playbooks and tabletop preparation |
| 1.1 | 2026-12-14 | Ahmad Sami | Completed tabletop and documented corrective procedures |

## 3. Version 1.0 - Initial Draft

### Added

- Incident response framework.
- Credential stuffing playbook.
- Web scanning playbook.
- Unauthorized administrative access playbook.
- Tabletop rehearsal procedure.
- Gap register template.
- Evidence handling requirements.
- Proposed escalation and recovery targets.

### Design Decisions

- Reuse the existing Task 1 detection pipeline.
- Maintain the existing detection thresholds.
- Retain Asia/Karachi as the assumed business timezone.
- Distinguish suspicious alerts from confirmed incidents.
- Separate laboratory actions from hypothetical
  production response actions.
- Select unauthorized administrative access for
  tabletop exercise TT-01.

## 4. Version 1.1 - Post-Rehearsal Improvements

Tabletop exercise TT-01 was conducted on 14 December 2026.

The detection pipeline reproduced three alerts from
25 simulated records with zero rejected records.

Five timestamped response decisions were recorded,
and four improvement areas were identified.

### Corrective Change Register

| Change ID | Related Gap | Updated Section | Improvement |
|---|---|---|---|
| CHG-01 | GAP-01 | PB-03 Section 10.1 | Maintenance authorization verification |
| CHG-02 | GAP-02 | PB-03 Section 10.2 | Alternative activity investigation |
| CHG-03 | GAP-03 | PB-03 Section 10.3 | Session containment verification |
| CHG-04 | GAP-04 | PB-03 Section 10.4 | Initial triage checklist and timing measurement |

### Additional Changes

- Completed the tabletop rehearsal report.
- Recorded actual UTC exercise decision timestamps.
- Preserved simulated authentication and web access logs.
- Calculated and checked SHA-256 evidence hashes.
- Recorded four findings in the gap register.
- Updated the unauthorized admin access playbook
  to version 1.1.
- Documented remaining technical limitations.

## 5. Verification and Remaining Limitations

All four corrective procedures have been documented.

The improvements address procedural weaknesses identified
during the tabletop exercise.

Additional maintenance authorization systems, privileged
activity logging and session management capabilities
have not been implemented in the laboratory.

The revised triage timing procedure requires a future
rehearsal to evaluate its effectiveness.

No production containment, eradication or recovery
effectiveness is claimed.

The existing detection thresholds and pipeline
implementation remain unchanged.

## 6. Supporting Documents

- [Incident Response Framework](README.md)
- [Updated Admin Access Playbook](unauthorized-admin-access.md)
- [Tabletop Rehearsal](tabletop-rehearsal.md)
- [Gap Register](gap-register.md)
- [Exercise Timeline](../evidence/tabletop/exercise-timeline.txt)
- [Evidence Hashes](../evidence/tabletop/source-hashes.sha256)

## 7. Document Control

- Author: Ahmad Sami
- Last updated: 2026-12-14
- Current runbook version: 1.1
- Status: Post-rehearsal improvements documented
