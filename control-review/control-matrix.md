# FreshCart - Control Effectiveness Matrix

## 1. Purpose

This matrix assesses selected security capabilities against ISO/IEC 27001:2022 Annex A and NIST CSF 2.0.

The assessment is limited to the FreshCart laboratory environment and does not establish production effectiveness or certification compliance.

## 2. Control Assessment Matrix

| ID | Assessed Capability | ISO 27001 Annex A | NIST CSF 2.0 | Evidence | Status | Priority |
|---|---|---|---|---|---|---|
| CT-01 | Authentication and web event logging | A.8.15 | PR.PS | EV-01, EV-02 | Partial | Medium |
| CT-02 | Log validation and timestamp normalization | A.8.15 | DE.AE | EV-03, EV-04, EV-09 | Effective | Low |
| CT-03 | Failed-login detection | A.8.16 | DE.CM | EV-05, EV-20 | Effective | Low |
| CT-04 | Suspicious web activity monitoring | A.8.16 | DE.CM | EV-06, EV-20 | Effective | Low |
| CT-05 | Off-hours administrative access monitoring | A.8.16 | DE.CM | EV-07, EV-08 | Effective | Low |
| CT-06 | Evidence integrity verification | A.5.28 | RS.AN | EV-10, EV-18 | Effective | Low |
| CT-07 | Incident investigation | A.5.25 | RS.AN | EV-12 | Partial | Medium |
| CT-08 | Incident response procedures | A.5.26 | RS.MA | EV-11, EV-17, EV-19 | Partial | High |
| CT-09 | Maintenance authorization evidence | A.8.32 | PR.PS | EV-13 | Gap | High |
| CT-10 | Privileged activity visibility | A.8.2, A.8.15 | DE.CM | EV-14 | Gap | High |
| CT-11 | Session lifecycle visibility | A.8.15 | DE.CM | EV-15 | Gap | High |
| CT-12 | Incident response timing | A.5.26 | RS.MA | EV-16 | Partial | Medium |
| CT-13 | Recovery verification | A.5.30 | RC.RP | EV-19 | Gap | High |

## 3. Assessment Boundaries

- Effective ratings apply only to demonstrated laboratory capabilities.
- Partial ratings indicate incomplete coverage or verification.
- Gap ratings indicate absent capabilities or insufficient evidence.
- Framework mappings represent analytical relationships, not compliance certification.
- Remediation priorities are proposed planning classifications.

## 4. Supporting Documents

- [Assessment Methodology](assessment-methodology.md)
- [Evidence Register](evidence-register.md)
- [Remediation Plan](remediation-plan.md)
- [CSV Control Matrix](control-matrix.csv)

## 5. Document Control

- Version: 1.0
- Author: Ahmad Sami
- Date: 2026-12-17
- Evidence baseline: Git commit 993f6a7
- Status: Draft control assessment