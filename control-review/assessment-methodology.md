# FreshCart - Control Effectiveness Assessment Methodology

## 1. Purpose

This assessment evaluates the effectiveness of selected
information security controls using evidence collected
from the FreshCart simulated laboratory.

The objective is to determine whether relevant controls
are operating, partially implemented or unsupported
by sufficient evidence.

## 2. Assessment Scope

The assessment covers:

- Simulated authentication and web access logs.
- Log parsing and validation.
- Automated security detection rules.
- Automated test results.
- Incident response playbooks.
- Tabletop exercise TT-01.
- Evidence preservation and integrity verification.
- Identified gaps and corrective procedures.

The assessment does not constitute a production audit
or ISO 27001 certification assessment.

## 3. Reference Frameworks

### ISO/IEC 27001:2022 Annex A

Selected Annex A controls will be mapped to relevant
laboratory capabilities and supporting evidence.

Official reference:

https://www.iso.org/standard/27001

### NIST Cybersecurity Framework 2.0

The assessment uses relevant cybersecurity outcomes
from the following six functions:

- Govern (GV)
- Identify (ID)
- Protect (PR)
- Detect (DE)
- Respond (RS)
- Recover (RC)

Official reference:

https://doi.org/10.6028/NIST.CSWP.29

Framework mappings represent analytical relationships
between assessed capabilities and security outcomes.
They do not establish full framework compliance.

## 4. Effectiveness Rating Criteria

| Status | Assessment Criteria |
|---|---|
| Effective | The assessed capability operates as intended within the laboratory and is supported by execution evidence or successful tests |
| Partial | Some capability or procedure exists, but implementation, coverage or verification remains incomplete |
| Gap | The required capability is absent or sufficient evidence of its operation is unavailable |

An Effective rating applies only to the assessed
laboratory capability, not necessarily the entire
referenced framework control.

## 5. Evidence Classification

| Evidence Type | Description |
|---|---|
| Execution evidence | Actual pipeline output and observed laboratory results |
| Test evidence | Named automated tests and recorded test results |
| Documentary evidence | Runbooks, procedures and assessment records |
| Tabletop evidence | Timestamped exercise decisions and observed findings |
| Integrity evidence | SHA-256 hashes and verification results |

Documented procedures alone do not establish
operational effectiveness.

Simulated response decisions must not be represented
as executed production actions.

## 6. Assessment Procedure

1. Identify a relevant security capability.
2. Identify the applicable ISO Annex A control.
3. Identify the corresponding NIST CSF 2.0 outcome.
4. Locate supporting evidence in the repository.
5. Record the exact file and line reference or test name.
6. Evaluate evidence against the assessed capability.
7. Assign an effectiveness rating.
8. Document the rating justification and limitations.
9. Define remediation or maintenance actions.
10. Assign an owner, due date and priority.
11. Verify the evidence references and matrix consistency.

## 7. Remediation Priorities

| Priority | Description |
|---|---|
| High | Significant weakness requiring prioritized remediation |
| Medium | Important improvement to control coverage or reliability |
| Low | Routine maintenance or minor improvement |

Remediation owners are fictional FreshCart roles.

Remediation due dates are proposed planning targets,
not confirmed client commitments.

## 8. Evidence Traceability

Every assessed control must reference a specific
repository artefact.

References must identify the relevant file and line
number, line range or automated test name.

Evidence references must be checked against the
assessed repository revision.

Missing evidence must be documented explicitly.

## 9. Assessment Limitations

- All laboratory systems and records are simulated.
- Successful detection does not prove prevention.
- Automated tests cover defined laboratory scenarios.
- Only one incident playbook was rehearsed.
- Production containment and recovery were not executed.
- Additional logging and authorization systems remain
  outside the implemented laboratory scope.
- Framework mappings do not establish certification.

## 10. Supporting Documents

- [Control Matrix](control-matrix.md)
- [Control Matrix CSV](control-matrix.csv)
- [Evidence Register](evidence-register.md)
- [Remediation Plan](remediation-plan.md)
- [Incident Response Runbook](../runbook/README.md)
- [Tabletop Rehearsal](../runbook/tabletop-rehearsal.md)

## 11. Document Control

- Version: 1.0
- Author: Ahmad Sami
- Date: 2026-12-16
- Evidence baseline: Git commit 993f6a7
- Status: Assessment methodology established
