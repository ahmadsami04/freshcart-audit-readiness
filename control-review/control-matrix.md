# FreshCart - Control Effectiveness Matrix

## 1. Purpose

This matrix assesses selected security capabilities against ISO/IEC 27001:2022 Annex A and NIST CSF 2.0.

The assessment is limited to the FreshCart laboratory environment and does not establish production effectiveness or certification compliance.

## 2. Control Assessment Matrix

| ID | Assessed Capability | ISO 27001 Annex A | NIST CSF 2.0 | Evidence | Status | Priority | Justification and Limitations | Remediation Action |
|---|---|---|---|---|---|---|---|---|
| CT-01 | Authentication and web event logging | A.8.15 | PR.PS-04 | EV-01, EV-02 | Partial | Medium | Authentication and web events are available, but broader event coverage is incomplete. | RM-01 |
| CT-02 | Log validation and timestamp normalization | A.8.15 | PR.PS-04, DE.AE | EV-03, EV-04, EV-09 | Effective | Low | All 18 parser tests passed. Validation and timestamp normalization are demonstrated within the laboratory. | Routine maintenance |
| CT-03 | Failed-login detection | A.8.16 | DE.CM | EV-05, EV-20 | Effective | Low | Laboratory execution and automated detection tests support the tested capability. | Routine maintenance |
| CT-04 | Suspicious web activity monitoring | A.8.16 | DE.CM | EV-06, EV-20 | Effective | Low | Laboratory results and automated tests support the implemented monitoring rule. | Routine maintenance |
| CT-05 | Off-hours administrative access monitoring | A.8.16 | DE.CM | EV-07, EV-08 | Effective | Low | Laboratory detection and business timezone tests support the assessed capability. | Routine maintenance |
| CT-06 | Evidence integrity verification | A.5.28 | RS.AN-07 | EV-10, EV-18 | Effective | Low | Both preserved log files passed SHA-256 verification. Production evidence authenticity remains outside scope. | Routine maintenance |
| CT-07 | Incident investigation | A.5.25 | RS.AN-03 | EV-12 | Partial | Medium | Investigation was performed, but incomplete records prevented confirmation of compromise and root cause. | RM-02 |
| CT-08 | Incident response procedures | A.5.2, A.5.24, A.5.26 | GV.RR-02, RS.MA | EV-11, EV-17, EV-19, EV-23 | Partial | High | Response decisions and corrective procedures are documented. Operational effectiveness remains unverified. | RM-03 |
| CT-09 | Maintenance authorization evidence | A.8.32 | PR.PS | EV-13 | Gap | High | Maintenance authorization could not be established from available evidence. | RM-04 |
| CT-10 | Privileged activity visibility | A.8.2, A.8.15 | DE.CM | EV-14 | Gap | High | Additional privileged activity records were unavailable. | RM-05 |
| CT-11 | Session lifecycle visibility | A.8.15 | DE.CM | EV-15 | Gap | High | Session lifecycle and termination records were unavailable. | RM-06 |
| CT-12 | Incident response timing | A.5.26 | RS.MA | EV-16 | Partial | Medium | Exercise timing was recorded, but alert receipt was not separately timestamped. An SLA violation was not established. | RM-07 |
| CT-13 | Recovery verification | A.5.26, A.5.30 | RC.RP | EV-19 | Gap | High | Sufficient evidence of recovery execution and effectiveness was unavailable. | RM-08 |
| CT-14 | Incident learning and improvement | A.5.27 | ID.IM-02, ID.IM-04 | EV-21, EV-17 | Partial | Medium | Four gaps resulted in documented procedural improvements, but their operational effectiveness remains unverified. | RM-09 |
| CT-15 | Incident communication and escalation | A.5.26 | RS.MA-04, RS.CO-02 | EV-22, EV-11 | Partial | Medium | Escalation decisions and stakeholder roles were documented, but actual notifications were not sent. | RM-10 |

## 3. Assessment Validation

Review date: 2026-12-18

- All 18 parser tests passed.
- All 28 detection tests passed.
- Both preserved evidence files passed SHA-256 verification.
- All 15 control ratings were reviewed against available evidence.
- Corrective procedure traceability was confirmed for four documented gaps.
- Existing control ratings and remediation priorities were retained.

## 4. Assessment Boundaries

- Effective ratings apply only to demonstrated laboratory capabilities.
- Partial ratings indicate incomplete coverage or verification.
- Gap ratings indicate absent capabilities or insufficient evidence.
- Framework mappings represent analytical relationships, not compliance certification.
- Full ISO control requirements have not been independently verified.
- Remediation priorities are proposed planning classifications.
- Documented corrective procedures do not establish operational effectiveness.

## 5. Supporting Documents

- [Assessment Methodology](assessment-methodology.md)
- [Evidence Register](evidence-register.md)
- [Remediation Plan](remediation-plan.md)
- [CSV Control Matrix](control-matrix.csv)

## 6. Document Control

- Version: 1.2
- Author: Ahmad Sami
- Date: 2026-12-18
- Evidence baseline: Git commit 993f6a7
- Status: Laboratory assessment reviewed; framework mappings provisional
