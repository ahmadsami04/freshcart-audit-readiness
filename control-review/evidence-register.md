# FreshCart - Control Assessment Evidence Register

## 1. Purpose

This register identifies repository evidence used to
evaluate selected information security controls.

All evidence originates from the simulated FreshCart
laboratory and its documented tabletop exercise.

## 2. Evidence Inventory

| Evidence ID | Evidence Source | Specific Reference | Demonstrated Capability |
|---|---|---|---|
| EV-01 | [Authentication logs](../logs/auth.log) | Lines 1-10 | Authentication event recording |
| EV-02 | [Web access logs](../logs/access.log) | Lines 1-15 | Web request recording |
| EV-03 | [Parser tests](../tests/test_parser.py) | test_invalid_authentication_records; test_invalid_web_records | Invalid record handling |
| EV-04 | [Parser tests](../tests/test_parser.py) | test_authentication_timezone_conversion; test_web_timezone_conversion | Timestamp normalization |
| EV-05 | [Pipeline output](../evidence/tabletop/pipeline-output.txt#L23-L36) | Lines 23-36 | Failed-login burst detection |
| EV-06 | [Pipeline output](../evidence/tabletop/pipeline-output.txt#L39-L57) | Lines 39-57 | Suspicious web activity detection |
| EV-07 | [Pipeline output](../evidence/tabletop/pipeline-output.txt#L60-L69) | Lines 60-69 | Off-hours admin access detection |
| EV-08 | [Detection tests](../tests/test_detection_rules.py) | test_off_hours_business_timezone_conversion | Business timezone evaluation |
| EV-09 | [Pipeline output](../evidence/tabletop/pipeline-output.txt#L74-L82) | Lines 74-82 | Successful pipeline execution |
| EV-10 | [Evidence hashes](../evidence/tabletop/source-hashes.sha256) | Lines 1-2 | Evidence integrity reference hashes |
| EV-11 | [Exercise timeline](../evidence/tabletop/exercise-timeline.txt#L2-L6) | Lines 2-6 | Timestamped response decisions |
| EV-12 | [Tabletop report](../runbook/tabletop-rehearsal.md#L91-L116) | Lines 91-116 | Incident investigation findings |
| EV-13 | [Gap register](../runbook/gap-register.md#L30-L54) | Lines 30-54 | Missing maintenance authorization evidence |
| EV-14 | [Gap register](../runbook/gap-register.md#L55-L77) | Lines 55-77 | Missing privileged activity evidence |
| EV-15 | [Gap register](../runbook/gap-register.md#L78-L98) | Lines 78-98 | Missing session lifecycle evidence |
| EV-16 | [Gap register](../runbook/gap-register.md#L99-L126) | Lines 99-126 | Exercise timing limitations |
| EV-17 | [Admin access playbook](../runbook/unauthorized-admin-access.md#L196-L275) | Lines 196-275 | Corrective response procedures |
| EV-18 | [Tabletop report](../runbook/tabletop-rehearsal.md#L39-L58) | Lines 39-58 | Laboratory execution and integrity results |
| EV-19 | [Tabletop report](../runbook/tabletop-rehearsal.md#L202-L220) | Lines 202-220 | Unverified response capabilities |
| EV-20 | [Detection tests](../tests/test_detection_rules.py) | test_combined_detection_rules | Combined detection engine verification |
| EV-21 | [Gap register](../runbook/gap-register.md#L143-L159) | Lines 143-159 | Incident learning and corrective procedure traceability |
| EV-22 | [Tabletop report](../runbook/tabletop-rehearsal.md#L180-L190) | Lines 180-190 | Incident communication and escalation decision |
| EV-23 | [Runbook roles](../runbook/README.md#L46-L58) | Lines 46-58 | Documented security roles and responsibilities in the simulated environment |

## 3. Evidence Reliability

Execution evidence and automated tests demonstrate
specific laboratory capabilities.

Tabletop decisions demonstrate response planning
and structured decision-making.

Documented procedures do not independently demonstrate
operational effectiveness.

Evidence hashes provide a reference for integrity
verification but do not independently establish
production evidence authenticity.

## 4. Evidence Limitations

- All log records are simulated.
- Production control operation has not been assessed.
- Only one incident response playbook was rehearsed.
- Production containment and recovery remain unverified.
- Additional privileged activity and session records
  are unavailable.

## 5. Evidence Maintenance

Evidence references must be checked whenever source
documents are modified.

The original tabletop execution evidence must be
preserved when documentation is corrected.

## 6. Document Control

- Version: 1.0
- Author: Ahmad Sami
- Date: 2026-12-16
- Status: Evidence inventory prepared
