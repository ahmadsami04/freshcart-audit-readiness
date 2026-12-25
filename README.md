# FreshCart Grocers - Audit Readiness Capstone

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Tests](https://img.shields.io/badge/Tests-46%20Passed-brightgreen)
![Controls](https://img.shields.io/badge/Controls-15-blue)
![Environment](https://img.shields.io/badge/Environment-Simulated-orange)
![Hosting](https://img.shields.io/badge/Hosting-GitHub%20Pages-success)

An evidence-driven cybersecurity capstone developed
by Ahmad Sami during the Ezitech Cybersecurity Internship.

The project integrates automated security detection,
incident response, control effectiveness assessment
and board-level risk reporting.

## Live Portfolio

[Explore the FreshCart Cybersecurity Dashboard](https://ahmadsami04.github.io/freshcart-audit-readiness/)

## Project Highlights

| Metric | Result |
|---|---:|
| Automated tests passed | 46 |
| Simulated records processed | 25 |
| Rejected log records | 0 |
| Security detection alerts | 3 |
| Incident response playbooks | 3 |
| Tabletop exercises completed | 1 |
| Security capabilities assessed | 15 |
| Effective controls | 5 |
| Partial controls | 6 |
| Control gaps | 4 |

## Project Deliverables

| Task | Deliverable | Resources |
|---|---|---|
| 01 | Security Detection Pipeline | [Source Code](scripts/) · [Tests](tests/) · [Execution Evidence](evidence/pipeline-output.txt) |
| 02 | Incident Response Runbook | [Runbook](runbook/README.md) · [Tabletop Report](runbook/tabletop-rehearsal.md) |
| 03 | Control Effectiveness Assessment | [Control Matrix](control-review/control-matrix.md) · [Remediation Plan](control-review/remediation-plan.md) |
| 04 | Board-Level Reporting | [Executive Summary](board-report/executive-summary.pdf) · [Audit Report](board-report/audit-readiness-report.md) |
| 05 | Publication and Handover | [Live Website](https://ahmadsami04.github.io/freshcart-audit-readiness/) · [Publication Documentation](#task-5---publication-and-project-handover) |

## Assessment Scope

All systems, accounts, incidents and logs are simulated.

The project demonstrates laboratory security capabilities
and does not establish production compliance or
ISO 27001 certification readiness.

---

## Task 4 - Board-Level Reporting

### Report Deliverables

- [Executive Summary (PDF)](board-report/executive-summary.pdf)
- [Executive Summary (Markdown)](board-report/executive-summary.md)
- [Detailed Audit-Readiness Report](board-report/audit-readiness-report.md)

### How the Reports Were Developed

- Task 1: Security monitoring results and automated testing evidence.
- Task 2: Incident response tabletop findings and identified procedural gaps.
- Task 3: Control effectiveness ratings, cited evidence and prioritized remediation actions.

The reports consolidate these findings into a board-level readiness assessment, three priority business risks and management recommendations.

The executive summary is two A4 pages.

## 1. Project Overview

This project is part of the Ezitech Cybersecurity Internship.

FreshCart Grocers is a fictional grocery retailer preparing
for an information security audit.

Task 1 establishes a repeatable security monitoring laboratory
that generates simulated authentication and web access logs,
normalizes records, detects suspicious activity and preserves
the original triggering evidence.

## 2. Development Environment

- Ubuntu 24.04 LTS (WSL2)
- Python 3.12.3
- pytest 9.2.0
- Visual Studio Code
- Git and GitHub

## 3. Project Structure

```text
freshcart-audit-readiness/
├── evidence/
│   ├── pipeline-output.txt
│   └── test-results.txt
├── logs/
│   ├── auth.log
│   └── access.log
├── scripts/
│   ├── generate_logs.py
│   ├── parser.py
│   ├── detection_rules.py
│   └── run_pipeline.py
├── tests/
│   ├── test_parser.py
│   └── test_detection_rules.py
├── .gitignore
├── requirements.txt
└── README.md
```

## 4. Installation and Setup

Use Ubuntu or Ubuntu running under WSL2.

Install the required system packages:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
```

From the project directory, create and activate
a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 5. Generate Sample Logs

```bash
python scripts/generate_logs.py
```

The generator creates:

- 10 simulated authentication records.
- 15 simulated web access records.
- 25 total log records.

The dataset includes normal activity and three
simulated suspicious activity scenarios.

## 6. Run the Log Parser

```bash
python scripts/parser.py
```

The parser extracts timestamps, source IP addresses,
usernames, authentication results, request paths and
HTTP status codes.

Timestamps are normalized to UTC. Invalid records
are counted, and original log lines are preserved.

## 7. Run the Complete Pipeline

```bash
python scripts/run_pipeline.py
```

This single command:

1. Generates simulated logs.
2. Parses authentication and web access records.
3. Executes all three detection rules.
4. Displays security alerts.
5. Prints the original triggering log lines.
6. Displays an execution summary.

The pipeline returns exit code 0 on successful processing
and exit code 1 when parsing errors are detected.

## 8. Detection Rules

| Rule                   | Detection Condition                                                | Severity |
| ---------------------- | ------------------------------------------------------------------ | -------- |
| FAILED_LOGIN_BURST     | At least 5 failed logins from the same IP within 5 minutes         | High     |
| HTTP_404_SCANNING      | At least 10 HTTP 404 responses from the same IP within 1 minute    | Medium   |
| OFF_HOURS_ADMIN_ACCESS | Successful admin login outside 08:00-18:00 Asia/Karachi local time | High     |

These thresholds and severity classifications are
laboratory assumptions, not universal security standards.

The parser normalizes timestamps to UTC. The off-hours
rule converts timestamps to the configured business
timezone (Asia/Karachi) using Python's zoneinfo module
before comparing local working hours.

## 9. Actual Pipeline Results

| Metric                    | Result |
| ------------------------- | -----: |
| Authentication records    |     10 |
| Web access records        |     15 |
| Total parsed records      |     25 |
| Rejected records          |      0 |
| Detection rules executed  |      3 |
| Security alerts generated |      3 |
| High severity alerts      |      2 |
| Medium severity alerts    |      1 |
| Exit code                 |      0 |

### Detected Events

| Alert                  | Source IP     | Triggering Records |
| ---------------------- | ------------- | -----------------: |
| Failed-login burst     | 198.51.100.25 |                  5 |
| HTTP 404 scanning      | 198.51.100.40 |                 10 |
| Off-hours admin access | 203.0.113.50  |                  1 |

Burst alerts preserve the records that initially
reach the configured detection threshold.

The complete execution output, including the exact
triggering log lines, is available here:

[Pipeline Execution Evidence](evidence/pipeline-output.txt)

## 10. Automated Testing

Run all automated tests:

```bash
python -m pytest tests/ -v
```

Run parser tests independently:

```bash
python -m pytest tests/test_parser.py -v
```

Run detection rule tests independently:

```bash
python -m pytest tests/test_detection_rules.py -v
```

### Test Coverage

| Test Category               | Passed |
| --------------------------- | -----: |
| Log parser                  |     18 |
| Failed-login detection      |      9 |
| HTTP 404 scanning detection |      7 |
| Off-hours admin detection   |     10 |
| Combined detection engine   |      2 |
| Total                       |     46 |

### Actual Test Output

Recorded on 11 December 2026:

```text
46 passed in 0.04s
```

Exit code: 0

All 46 automated tests passed locally in Ubuntu WSL2.

Tests cover valid and malformed records, invalid IP
addresses, timezone normalization, threshold boundaries,
events outside detection windows, different source IPs,
normal activity, duplicate alert prevention and combined
rule execution.

The tests use independent simulated inputs rather than
relying exclusively on the generated sample logs.

A dedicated business timezone regression test verifies
that 06:00 UTC (11:00 Pakistan time) is treated as
normal working activity, while 13:00 UTC (18:00 Pakistan
time) correctly triggers an off-hours alert.

[Complete Automated Test Results](evidence/test-results.txt)

## 11. Reproduce Execution Evidence

```bash
python scripts/run_pipeline.py > evidence/pipeline-output.txt
python -m pytest tests/ -v > evidence/test-results.txt
```

Test execution times may vary between runs.

## 12. Security and Business Relevance

The failed-login rule helps identify potential
unauthorized account access attempts.

The HTTP 404 rule helps identify possible reconnaissance
against web application resources.

The off-hours administrative access rule helps identify
unusual privileged account activity.

These alerts support investigation and evidence collection.
An alert does not independently establish that an attack
or security incident has occurred.

## 13. Limitations

- All records are generated laboratory data.
- The parser supports the defined simulated log formats.
- Detection thresholds require validation before production use.
- Distributed or low-frequency attacks may evade these rules.
- Legitimate activity may trigger false-positive alerts.
- Administrator detection uses the simulated admin username.
- Business working hours are assumed to be 08:00-18:00
  in the Asia/Karachi timezone. This assumption must
  be confirmed with the client before production use.
- Further threshold tuning against realistic benign
  traffic, including shared NAT scenarios, remains
  outside the current laboratory scope.
- Continuous monitoring, external alert delivery and
  production system integration are outside Task 1 scope.
- Automated tests demonstrate laboratory behavior,
  not production control effectiveness.

## 14. Task 1 Completion Summary

| Deliverable                | Status    |
| -------------------------- | --------- |
| Ubuntu security laboratory | Completed |
| Simulated log generation   | Completed |
| Structured log parser      | Completed |
| Three detection rules      | Completed |
| Single-command pipeline    | Completed |
| Automated parser tests     | Completed |
| Automated detection tests  | Completed |
| Execution evidence         | Completed |
| Reproduction documentation | Completed |

## 15. Disclaimer

FreshCart Grocers is a fictional educational case study.

All usernames, IP addresses, logs and security scenarios
are simulated. No real people, production systems or
confidential information are involved.

This project does not establish formal ISO 27001 certification.

---

## Task 2 - Incident Response Runbook and Tabletop Rehearsal

### Overview

Task 2 extends the FreshCart detection pipeline with
structured incident response procedures, a documented
tabletop rehearsal and evidence-based runbook improvements.

All exercise activities use simulated laboratory data.

### Incident Response Playbooks

| Playbook | Detection Rule | Severity |
|---|---|---|
| [Credential Stuffing](runbook/credential-stuffing.md) | FAILED_LOGIN_BURST | High |
| [Web Scanning](runbook/web-scanning.md) | HTTP_404_SCANNING | Medium |
| [Unauthorized Admin Access](runbook/unauthorized-admin-access.md) | OFF_HOURS_ADMIN_ACCESS | High |

Each playbook covers detection, containment, eradication,
recovery and communication.

### Runbook Documentation

- [Incident Response Framework](runbook/README.md)
- [Tabletop Rehearsal Report](runbook/tabletop-rehearsal.md)
- [Incident Response Gap Register](runbook/gap-register.md)
- [Runbook Change Log](runbook/change-log.md)

### Tabletop Exercise Results

Exercise TT-01 was conducted on 14 December 2026
using the suspected unauthorized administrative
access scenario.

| Metric | Result |
|---|---|
| Parsed log records | 25 |
| Rejected records | 0 |
| Detection alerts | 3 |
| Automated tests passed | 46 |
| Preserved log files verified | 2 |
| Timestamped response decisions | 5 |
| Identified improvement areas | 4 |
| Documented corrective procedures | 4 |
| Updated runbook version | 1.1 |

The exercise independently verified that the suspicious
administrative login occurred at 04:30 PKT, outside
the assumed authorized business working hours.

Account compromise was not confirmed.

### Reproducing the Tabletop Exercise

Run the following commands from the repository root
using Ubuntu or an equivalent Linux environment.

Activate the existing Python virtual environment:

```bash
source .venv/bin/activate
```

Run the automated tests:

```bash
python -m pytest tests/ -q
```

Execute the detection pipeline:

```bash
python scripts/run_pipeline.py
```

Verify the preserved tabletop evidence:

```bash
sha256sum -c evidence/tabletop/source-hashes.sha256
```

Identify the triggering authentication event:

```bash
grep -nF '203.0.113.50' evidence/tabletop/auth.log
```

Review all preserved authentication records:

```bash
cat -n evidence/tabletop/auth.log
```

Independently verify the business-local timestamp:

```bash
TZ=Asia/Karachi date -d '2026-12-10T23:30:00+00:00' '+%Y-%m-%d %H:%M:%S %Z'
```

Review the recorded exercise decisions:

```bash
cat evidence/tabletop/exercise-timeline.txt
```

To repeat the tabletop, create a separate evidence
directory and record new UTC timestamps for each
decision. Do not overwrite the original TT-01 evidence.

Follow the selected playbook, evaluate all five response
stages, record evidence limitations and document any
new findings.

### Tabletop Evidence

- [Preserved Authentication Logs](evidence/tabletop/auth.log)
- [Preserved Web Access Logs](evidence/tabletop/access.log)
- [Pipeline Execution Output](evidence/tabletop/pipeline-output.txt)
- [SHA-256 Evidence Hashes](evidence/tabletop/source-hashes.sha256)
- [Timestamped Decision Timeline](evidence/tabletop/exercise-timeline.txt)

### Post-Rehearsal Improvements

Four corrective procedures were introduced:

1. Maintenance authorization verification.
2. Alternative privileged activity investigation.
3. Session containment verification.
4. Standardized initial triage and timing measurement.

These improvements are documented in the unauthorized
admin access playbook version 1.1 and linked to the
corresponding findings in the gap register.

### Limitations

- All systems, accounts and evidence are simulated.
- Account compromise and root cause remain unconfirmed.
- Containment, eradication, recovery and communication
  actions were evaluated as simulated decisions.
- Additional production logging and authorization
  capabilities have not been implemented.
- Revised triage timing requires a future rehearsal.
- The business timezone remains a client-confirmation
  requirement.

The exercise demonstrates structured incident response
decision-making and evidence handling, not verified
production incident resolution.

### Task 2 Document Control

- Author: Ahmad Sami
- Completed exercise date: 2026-12-14
- Runbook version: 1.1
- Status: Tabletop completed and corrective procedures documented

## Task 3 - Control Effectiveness Assessment

### Overview

The assessment evaluates 15 security capabilities mapped to selected ISO/IEC 27001:2022 Annex A controls and NIST CSF 2.0 outcomes.

### Assessment Results

| Rating | Controls |
|---|---:|
| Effective | 5 |
| Partial | 6 |
| Gap | 4 |
| Total | 15 |

The assessment contains 23 evidence references and 10 proposed remediation actions, including owners, priorities and due dates.

### Deliverables

- [Control Review](control-review/README.md)
- [Assessment Methodology](control-review/assessment-methodology.md)
- [Control Matrix](control-review/control-matrix.md)
- [CSV Control Matrix](control-review/control-matrix.csv)
- [Evidence Register](control-review/evidence-register.md)
- [Remediation Plan](control-review/remediation-plan.md)

### Reproducing and Verifying Evidence

Follow the environment setup and tabletop reproduction instructions documented in Task 2.

From the repository root, run:

```bash
python3 -m pytest -q
python3 scripts/run_pipeline.py
sha256sum -c evidence/tabletop/source-hashes.sha256
```

Expected laboratory results:

- 46 automated tests passed.
- 25 simulated records parsed.
- Three detection alerts generated.
- Both preserved log files pass integrity verification.

Review the evidence register for specific file references, line ranges and automated test names.

Preserve original tabletop evidence when reproducing laboratory results. Do not overwrite historical exercise records.

### Assessment Limitations

- Results apply only to the simulated laboratory environment.
- The 15 assessed capabilities cover 11 distinct ISO Annex A references.
- Framework mappings remain provisional.
- Production effectiveness and certification compliance are not established.
- All 10 proposed remediation actions remain open.

### Document Control

- Version: 1.2
- Author: Ahmad Sami
- Date: 2026-12-18
- Status: Laboratory control assessment reviewed

## Task 4 - Board-Level Audit-Readiness Report

### Overview

Task 4 translates the technical findings from Tasks 1–3 into a management-focused audit-readiness assessment.

### Deliverables

- [Board-Level Executive Summary](board-report/executive-summary.md)
- [Executive Summary PDF](board-report/executive-summary.pdf)
- [Detailed Audit-Readiness Report](board-report/audit-readiness-report.md)

### Development Approach

- Task 1 provided security monitoring and automated testing evidence.
- Task 2 provided incident response findings and identified procedural gaps.
- Task 3 provided control effectiveness ratings, evidence references and remediation priorities.

### Key Results

- 15 security capabilities assessed.
- 5 effective, 6 partial and 4 gap ratings.
- 3 priority business risks identified.
- 10 proposed remediation actions.
- 25 local report references validated.
- Executive summary verified at two A4 pages.

### Management Recommendation

Continue audit preparation while addressing identified gaps and independently verifying operational effectiveness.

The assessment remains limited to a simulated laboratory environment and does not establish certification compliance.

### Document Control

- Version: 1.0
- Author: Ahmad Sami
- Date: 2026-12-21
- Status: Prepared for management review

---

## Task 5 - Publication and Project Handover

### Live Portfolio

The complete FreshCart cybersecurity audit-readiness
package is published using GitHub Pages.

Live website:

https://ahmadsami04.github.io/freshcart-audit-readiness/

The website presents:

- Project overview and laboratory metrics.
- Security detection pipeline.
- Incident response playbooks and tabletop rehearsal.
- Control effectiveness assessment.
- Board-level executive summary and audit report.
- Evidence screenshots.

### Evidence Screenshots

#### Detection Pipeline

![Pipeline Execution](docs/assets/screenshots/pipeline.png)

#### Incident Response Runbook

![Incident Response Runbook](docs/assets/screenshots/runbook.png)

#### Control Effectiveness Matrix

![Control Matrix](docs/assets/screenshots/control-matrix.png)

#### Board-Level Executive Summary

![Board Report](docs/assets/screenshots/board-report.png)

### Technical Decisions and Trade-offs

| Decision | Reason | Trade-off |
|---|---|---|
| Python detection pipeline | Simple, reproducible implementation | Limited compared with enterprise SIEM platforms |
| Simulated laboratory logs | Safe and repeatable security testing | Cannot represent every production scenario |
| Threshold-based detection | Transparent and explainable alerts | Requires tuning against representative traffic |
| Asia/Karachi business timezone | Explicit and consistent working-hours evaluation | Requires confirmation before production deployment |
| SHA-256 evidence hashing | Reproducible integrity verification | Does not independently establish evidence authenticity |
| Markdown and CSV documentation | Portable, readable and version-controlled | Less automation than enterprise GRC platforms |
| Static HTML, CSS and JavaScript | Lightweight portfolio without backend dependencies | Dashboard metrics are manually maintained |
| GitHub Pages | Free and publicly accessible hosting | Unsuitable for confidential production evidence |

### Run the Portfolio Locally

From the repository root, execute:

```bash
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open http://localhost:8000 in your browser.

### Project Walkthrough

[Watch the Project Walkthrough (2:45)](https://youtu.be/9zcFcP5w8XE)

### Final Assessment Position

The laboratory demonstrates:

- 46 passing automated tests.
- 25 successfully parsed simulated log records.
- Three security detection alerts.
- Three incident response playbooks.
- One completed tabletop rehearsal.
- Fifteen assessed security capabilities.
- Five Effective, six Partial and four Gap ratings.

Further remediation and production verification are
required before certification readiness can be established.

All systems, incidents and evidence are simulated.

### Project Author

Ahmad Sami

Cybersecurity Internship - Ezitech Software House

December 2026
