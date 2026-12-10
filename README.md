# FreshCart Grocers - Audit Readiness Capstone

## Project Overview

This project is part of the Ezitech Cybersecurity Internship.

FreshCart Grocers is a fictional grocery retailer preparing
for its first ISO/IEC 27001 certification audit.

## Task 1 - Security Log Lab and Detection Pipeline

This task develops a repeatable security monitoring laboratory
using Ubuntu WSL2 and Python.

## Development Environment

- Ubuntu 24.04 LTS (WSL2)
- Python 3.12.3
- pytest 9.2.0
- Visual Studio Code
- Git and GitHub

## Environment Setup

Run the following commands inside Ubuntu:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Generate Sample Logs

```bash
python scripts/generate_logs.py
```

## Run the Log Parser

```bash
python scripts/parser.py
```

## Run the Complete Detection Pipeline

```bash
python scripts/run_pipeline.py
```

This command generates sample logs, parses the records,
executes the detection rules and displays security alerts
with their original triggering log lines.

## Detection Rules

| Rule                   | Threshold                                      | Severity |
| ---------------------- | ---------------------------------------------- | -------- |
| Failed-login burst     | 5 failures within 5 minutes per IP             | High     |
| HTTP 404 scanning      | 10 HTTP 404 responses within 1 minute per IP   | Medium   |
| Off-hours admin access | Successful admin login outside 08:00-18:00 UTC | High     |

These thresholds are defined for the simulated laboratory.

## Initial Pipeline Results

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

## Automated Testing

Independent pytest tests are planned for the parser
and all three detection rules.

## Disclaimer

All logs, usernames, IP addresses and security scenarios
are simulated laboratory data.

No real people, production systems or confidential
information are involved.

This project does not represent formal ISO 27001 certification.
