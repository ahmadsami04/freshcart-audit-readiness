from datetime import datetime, timedelta, timezone

import pytest

from scripts.detection_rules import (
    detect_failed_logins,
    detect_web_scanning,
    detect_off_hours_admin,
    run_detection_rules,
)


BASE_TIME = datetime(
    2026, 12, 11, 10, 0, tzinfo=timezone.utc
)


def auth_record(seconds=0, ip="192.0.2.75",
                username="admin", result="failed"):
    return {
        "event_type": "authentication",
        "timestamp": BASE_TIME + timedelta(seconds=seconds),
        "source_ip": ip,
        "username": username,
        "result": result,
        "raw_line": f"Simulated auth event {seconds} {ip}",
    }


def web_record(seconds=0, ip="192.0.2.85",
               status=404):
    return {
        "event_type": "web_access",
        "timestamp": BASE_TIME + timedelta(seconds=seconds),
        "source_ip": ip,
        "status_code": status,
        "path": f"/page-{seconds}",
        "raw_line": f"Simulated web event {seconds} {ip}",
    }


# Rule 1: Failed-login burst

def test_failed_login_threshold():
    records = [auth_record(i * 30) for i in range(5)]

    alerts = detect_failed_logins(records)

    assert len(alerts) == 1
    assert alerts[0]["rule"] == "FAILED_LOGIN_BURST"
    assert alerts[0]["severity"] == "HIGH"
    assert alerts[0]["event_count"] == 5
    assert alerts[0]["source_ip"] == "192.0.2.75"
    assert alerts[0]["raw_lines"] == [
        record["raw_line"] for record in records
    ]


def test_failed_login_below_threshold():
    records = [auth_record(i * 30) for i in range(4)]

    assert detect_failed_logins(records) == []


def test_failed_login_outside_window():
    records = [auth_record(i * 100) for i in range(5)]

    assert detect_failed_logins(records) == []


def test_failed_login_exact_window_boundary():
    records = [auth_record(i * 75) for i in range(5)]

    assert len(detect_failed_logins(records)) == 1


def test_failed_login_different_ips():
    records = [
        auth_record(i * 10, ip=f"192.0.2.{i + 1}")
        for i in range(5)
    ]

    assert detect_failed_logins(records) == []


def test_successful_logins_do_not_trigger():
    records = [
        auth_record(i * 10, result="accepted")
        for i in range(6)
    ]

    assert detect_failed_logins(records) == []


def test_failed_login_duplicate_alert_prevention():
    records = [auth_record(i * 10) for i in range(8)]

    assert len(detect_failed_logins(records)) == 1


def test_failed_login_second_separate_burst():
    records = [
        auth_record(i * 10) for i in range(5)
    ] + [
        auth_record(600 + i * 10) for i in range(5)
    ]

    assert len(detect_failed_logins(records)) == 2


def test_failed_login_unsorted_records():
    records = [auth_record(i * 30) for i in range(5)]

    alerts = detect_failed_logins(list(reversed(records)))

    assert len(alerts) == 1
    assert alerts[0]["timestamp"] == records[-1]["timestamp"]


# Rule 2: HTTP 404 scanning

def test_web_scan_threshold():
    records = [web_record(i * 5) for i in range(10)]

    alerts = detect_web_scanning(records)

    assert len(alerts) == 1
    assert alerts[0]["rule"] == "HTTP_404_SCANNING"
    assert alerts[0]["severity"] == "MEDIUM"
    assert alerts[0]["event_count"] == 10
    assert alerts[0]["raw_lines"] == [
        record["raw_line"] for record in records
    ]


def test_web_scan_below_threshold():
    records = [web_record(i * 5) for i in range(9)]

    assert detect_web_scanning(records) == []


def test_web_scan_outside_window():
    records = [web_record(i * 10) for i in range(10)]

    assert detect_web_scanning(records) == []


def test_web_scan_exact_window_boundary():
    seconds = [0, 5, 10, 15, 20, 25, 30, 40, 50, 60]

    records = [web_record(value) for value in seconds]

    assert len(detect_web_scanning(records)) == 1


def test_web_scan_different_ips():
    records = [
        web_record(i, ip=f"192.0.2.{i + 1}")
        for i in range(10)
    ]

    assert detect_web_scanning(records) == []


def test_successful_web_requests_do_not_trigger():
    records = [
        web_record(i, status=200)
        for i in range(12)
    ]

    assert detect_web_scanning(records) == []


def test_web_scan_duplicate_alert_prevention():
    records = [web_record(i * 3) for i in range(15)]

    assert len(detect_web_scanning(records)) == 1


# Rule 3: Off-hours administrative access

@pytest.mark.parametrize("hour", [0, 2, 13, 23])
def test_off_hours_admin_detected(hour):
    record = auth_record(result="accepted")

    record["timestamp"] = BASE_TIME.replace(hour=hour)

    alerts = detect_off_hours_admin([record])

    assert len(alerts) == 1
    assert alerts[0]["rule"] == "OFF_HOURS_ADMIN_ACCESS"
    assert alerts[0]["severity"] == "HIGH"
    assert alerts[0]["raw_lines"] == [record["raw_line"]]


@pytest.mark.parametrize("hour", [3, 6, 12])
def test_working_hours_admin_not_detected(hour):
    record = auth_record(result="accepted")

    record["timestamp"] = BASE_TIME.replace(hour=hour)

    assert detect_off_hours_admin([record]) == []


def test_off_hours_non_admin_not_detected():
    record = auth_record(
        username="cashier", result="accepted"
    )

    record["timestamp"] = BASE_TIME.replace(hour=23)

    assert detect_off_hours_admin([record]) == []


def test_off_hours_failed_admin_not_detected():
    record = auth_record(result="failed")

    record["timestamp"] = BASE_TIME.replace(hour=23)

    assert detect_off_hours_admin([record]) == []


# Combined detection engine

def test_empty_records():
    assert run_detection_rules([]) == []


def test_combined_detection_rules():
    records = [
        auth_record(i * 30) for i in range(5)
    ]

    records += [
        web_record(600 + i * 5) for i in range(10)
    ]

    admin = auth_record(result="accepted")
    admin["timestamp"] = BASE_TIME.replace(hour=23)

    records.append(admin)

    alerts = run_detection_rules(records)

    assert len(alerts) == 3

    assert [alert["rule"] for alert in alerts] == [
        "FAILED_LOGIN_BURST",
        "HTTP_404_SCANNING",
        "OFF_HOURS_ADMIN_ACCESS",
    ]

    assert all(alert["raw_lines"] for alert in alerts)

def test_off_hours_business_timezone_conversion():
    record = auth_record(result="accepted")

    # 06:00 UTC = 11:00 Pakistan time.
    # This must not generate an alert.
    record["timestamp"] = BASE_TIME.replace(hour=6)
    assert detect_off_hours_admin([record]) == []

    # 13:00 UTC = 18:00 Pakistan time.
    # This must generate an off-hours alert.
    record["timestamp"] = BASE_TIME.replace(hour=13)
    alerts = detect_off_hours_admin([record])

    assert len(alerts) == 1
    assert alerts[0]["rule"] == "OFF_HOURS_ADMIN_ACCESS"
