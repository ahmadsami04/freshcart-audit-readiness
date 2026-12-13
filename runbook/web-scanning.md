# Playbook 02 - Suspected Web Scanning

## 1. Incident Overview

- Incident ID: PB-02
- Detection rule: HTTP_404_SCANNING
- Initial severity: Medium
- Response owner: Security Analyst
- Escalation owner: Incident Lead
- Environment: Simulated FreshCart laboratory

Web scanning involves probing a web application to identify
available resources, exposed services or potential security
weaknesses.

Repeated HTTP 404 responses may indicate reconnaissance,
but may also result from broken links, legitimate crawlers
or application configuration errors.

## 2. Detect

### Detection Criteria

The FreshCart pipeline generates an alert when ten or more
HTTP 404 responses originate from the same source IP
within a sixty-second window.

### Investigation Procedure

1. Review the HTTP_404_SCANNING alert.
2. Record the source IP, event count and alert timestamp.
3. Preserve the exact triggering web access log lines.
4. Review requested paths and their sequence.
5. Check for successful requests from the same source IP.
6. Determine whether sensitive application resources
   appear to have been targeted.
7. Consider legitimate crawlers, broken links, shared NAT
   and authorized security testing.

### Decision Criteria

- Treat unexplained repeated requests as suspicious
  reconnaissance requiring investigation.
- Escalate to High severity if additional evidence
  indicates unauthorized access, exploitation or
  exposure of sensitive information.
- Record uncertainty when the available evidence
  cannot establish malicious intent.

An HTTP 404 response alone does not establish that
a vulnerability exists or has been exploited.

## 3. Contain

Proposed production response actions:

1. Notify the Incident Lead.
2. Apply temporary request rate limits where appropriate.
3. Review existing web application firewall controls.
4. Consider temporary source IP restrictions after
   assessing legitimate traffic and business impact.
5. Restrict access to sensitive administrative resources
   where unauthorized exposure is identified.
6. Preserve relevant logs before modifying configurations.

Avoid blocking legitimate customers or authorized
services solely because a detection threshold was exceeded.

All containment actions require appropriate authorization.

## 4. Eradicate

1. Investigate potentially exposed application resources.
2. Correct confirmed access-control weaknesses.
3. Remove unnecessary public-facing services or resources.
4. Apply approved security updates where required.
5. Correct insecure web server configurations.
6. Repair broken links if they contributed to the alert.
7. Review firewall and monitoring configurations.

Do not assume that a vulnerability exists solely because
repeated HTTP 404 responses were detected.

## 5. Recover

1. Verify normal web application functionality.
2. Confirm legitimate users can access required services.
3. Validate approved configuration changes.
4. Remove temporary restrictions when authorized.
5. Confirm web logging and detection remain operational.
6. Monitor for recurring suspicious activity during
   a proposed 24-hour observation period.
7. Obtain Incident Lead approval before closure.

### Recovery Criteria

- Confirmed security weaknesses have been addressed.
- Legitimate application functionality is restored.
- Monitoring and logging remain operational.
- No unexplained recurrence is observed during the
  agreed monitoring period.
- Remaining risks are documented and accepted.

## 6. Communicate

| Stakeholder | Communication |
|---|---|
| Security Analyst | Record alert details and findings |
| Incident Lead | Escalate within the proposed 60-minute target |
| IT Administrator | Coordinate approved technical actions |
| Business Owner | Assess customer and service impact |
| Compliance Lead | Assess potential information exposure |

The proposed initial review target is 30 minutes.

Escalate immediately if evidence indicates successful
exploitation or unauthorized access.

External notifications require authorization and an
assessment of actual incident impact and applicable
legal or contractual obligations.

## 7. Evidence Requirements

- Original web access log records.
- HTTP_404_SCANNING alert output.
- Exact triggering log lines.
- Source IP and requested paths.
- HTTP response codes and event timestamps.
- Investigation findings and decision timestamps.
- Approved containment and remediation records.
- Recovery verification and closure decision.

Supporting laboratory evidence:

- [Web Access Logs](../logs/access.log)
- [Pipeline Output](../evidence/pipeline-output.txt)
- [Detection Rules](../scripts/detection_rules.py)
- [Automated Tests](../evidence/test-results.txt)

## 8. Known Limitations

- Legitimate crawlers may trigger false-positive alerts.
- Broken links may produce repeated HTTP 404 responses.
- Shared NAT may combine unrelated user requests.
- Distributed scanning may evade per-IP thresholds.
- Slow scanning may evade the sixty-second window.
- Scanning that does not generate HTTP 404 responses
  may not be detected by this rule.
- The simulated logs cannot establish successful
  exploitation or actual business impact.

Production detection thresholds require validation
against representative web traffic.

## 9. Laboratory Execution Boundary

Detection and evidence collection can be performed using
the existing simulated FreshCart pipeline.

Firewall changes, IP restrictions, application patching
and stakeholder notifications are proposed response
actions only.

No real websites, networks or production systems are
scanned or modified during this exercise.

## 10. Document Control

- Version: 1.0
- Author: Ahmad Sami
- Date: 2026-12-13
- Status: Initial draft, pending validation
