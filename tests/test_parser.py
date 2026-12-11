from datetime import datetime, timezone

import pytest

from scripts.parser import (
    parse_auth_line,
    parse_web_line,
    parse_log_file,
)


def test_valid_failed_authentication():
    line = (
        "2026-12-11T10:00:00+00:00 shop "
        "sshd[1234]: Failed password for cashier "
        "from 192.0.2.55 port 50000 ssh2"
    )

    record = parse_auth_line(line)

    assert record is not None
    assert record["event_type"] == "authentication"
    assert record["username"] == "cashier"
    assert record["source_ip"] == "192.0.2.55"
    assert record["result"] == "failed"
    assert record["raw_line"] == line


def test_valid_successful_authentication():
    line = (
        "2026-12-11T09:00:00+00:00 shop "
        "sshd[1235]: Accepted password for manager "
        "from 192.0.2.60 port 50001 ssh2"
    )

    record = parse_auth_line(line)

    assert record is not None
    assert record["result"] == "accepted"
    assert record["username"] == "manager"


def test_invalid_user_authentication():
    line = (
        "2026-12-11T09:00:00+00:00 shop "
        "sshd[1236]: Failed password for invalid user "
        "unknown from 192.0.2.70 port 50002 ssh2"
    )

    record = parse_auth_line(line)

    assert record is not None
    assert record["username"] == "unknown"
    assert record["result"] == "failed"


def test_authentication_timezone_conversion():
    line = (
        "2026-12-11T13:00:00+03:00 shop "
        "sshd[1237]: Accepted password for employee "
        "from 192.0.2.80 port 50003 ssh2"
    )

    record = parse_auth_line(line)

    assert record["timestamp"] == datetime(
        2026, 12, 11, 10, 0, tzinfo=timezone.utc
    )


@pytest.mark.parametrize("line", [
    "",
    "Malformed authentication log",
    "2026-12-11T09:00:00+00:00 shop sshd[1]: Failed password for admin from 999.1.1.1 port 22 ssh2",
    "2026-12-11T09:00:00 shop sshd[1]: Failed password for admin from 192.0.2.1 port 22 ssh2",
    "invalid-date shop sshd[1]: Failed password for admin from 192.0.2.1 port 22 ssh2",
])
def test_invalid_authentication_records(line):
    assert parse_auth_line(line) is None


def test_valid_web_access():
    line = (
        '192.0.2.90 - - [11/Dec/2026:10:00:00 +0000] '
        '"GET /catalog HTTP/1.1" 200 512'
    )

    record = parse_web_line(line)

    assert record is not None
    assert record["event_type"] == "web_access"
    assert record["source_ip"] == "192.0.2.90"
    assert record["method"] == "GET"
    assert record["path"] == "/catalog"
    assert record["status_code"] == 200
    assert record["raw_line"] == line


def test_web_404_record():
    line = (
        '192.0.2.91 - - [11/Dec/2026:10:01:00 +0000] '
        '"GET /missing HTTP/1.1" 404 128'
    )

    record = parse_web_line(line)

    assert record is not None
    assert record["status_code"] == 404


def test_web_timezone_conversion():
    line = (
        '192.0.2.92 - - [11/Dec/2026:13:00:00 +0300] '
        '"GET / HTTP/1.1" 200 100'
    )

    record = parse_web_line(line)

    assert record["timestamp"] == datetime(
        2026, 12, 11, 10, 0, tzinfo=timezone.utc
    )


@pytest.mark.parametrize("line", [
    "",
    "Malformed web access log",
    '999.1.1.1 - - [11/Dec/2026:10:00:00 +0000] "GET / HTTP/1.1" 200 100',
    '192.0.2.1 - - [11/Dec/2026:10:00:00 +0000] "GET / HTTP/1.1" 999 100',
    '192.0.2.1 - - [invalid-date] "GET / HTTP/1.1" 200 100',
])
def test_invalid_web_records(line):
    assert parse_web_line(line) is None


def test_parse_log_file_counts(tmp_path):
    log_file = tmp_path / "sample.log"

    valid_line = (
        '192.0.2.100 - - [11/Dec/2026:10:00:00 +0000] '
        '"GET / HTTP/1.1" 200 100'
    )

    log_file.write_text(
        valid_line + "\nMalformed line\n",
        encoding="utf-8"
    )

    records, rejected = parse_log_file(
        log_file, parse_web_line
    )

    assert len(records) == 1
    assert rejected == 1
    assert records[0]["raw_line"] == valid_line
