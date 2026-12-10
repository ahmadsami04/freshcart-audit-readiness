import re
from datetime import datetime, timezone
from pathlib import Path
from ipaddress import ip_address


BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"


# Authentication log pattern
AUTH_PATTERN = re.compile(
    r"^(?P<timestamp>\S+)\s+"
    r"(?P<hostname>\S+)\s+"
    r"sshd\[\d+\]:\s+"
    r"(?P<result>Accepted|Failed)\s+password\s+"
    r"for\s+(?:invalid user\s+)?"
    r"(?P<username>\S+)\s+"
    r"from\s+(?P<ip>\S+)\s+"
    r"port\s+\d+\s+ssh2$"
)


# Web access log pattern
WEB_PATTERN = re.compile(
    r'^(?P<ip>\S+)\s+-\s+-\s+'
    r'\[(?P<timestamp>[^\]]+)\]\s+'
    r'"(?P<method>\S+)\s+'
    r'(?P<path>\S+)\s+'
    r'HTTP/[\d.]+"\s+'
    r'(?P<status>\d{3})\s+'
    r'(?P<size>\d+|-)$'
)


def parse_auth_line(line):
    """Convert an authentication log into a record."""

    raw_line = line.rstrip("\r\n")
    match = AUTH_PATTERN.fullmatch(raw_line)

    if not match:
        return None

    data = match.groupdict()

    try:
        timestamp = datetime.fromisoformat(
            data["timestamp"]
        )

        if timestamp.tzinfo is None:
            return None

        source_ip = str(ip_address(data["ip"]))

    except ValueError:
        return None

    return {
        "event_type": "authentication",
        "timestamp": timestamp.astimezone(timezone.utc),
        "hostname": data["hostname"],
        "username": data["username"],
        "source_ip": source_ip,
        "result": data["result"].lower(),
        "raw_line": raw_line,
    }


def parse_web_line(line):
    """Convert a web access log into a record."""

    raw_line = line.rstrip("\r\n")
    match = WEB_PATTERN.fullmatch(raw_line)

    if not match:
        return None

    data = match.groupdict()

    try:
        timestamp = datetime.strptime(
            data["timestamp"],
            "%d/%b/%Y:%H:%M:%S %z"
        )

        source_ip = str(ip_address(data["ip"]))
        status = int(data["status"])

        if not 100 <= status <= 599:
            return None

    except ValueError:
        return None

    return {
        "event_type": "web_access",
        "timestamp": timestamp.astimezone(timezone.utc),
        "source_ip": source_ip,
        "method": data["method"],
        "path": data["path"],
        "status_code": status,
        "raw_line": raw_line,
    }


def parse_log_file(file_path, parser_function):
    """Parse a log file and count rejected lines."""

    records = []
    rejected = 0

    with open(file_path, encoding="utf-8") as file:
        for line in file:
            record = parser_function(line)

            if record is None:
                rejected += 1
            else:
                records.append(record)

    return records, rejected


def main():
    auth_records, auth_rejected = parse_log_file(
        LOG_DIR / "auth.log",
        parse_auth_line
    )

    web_records, web_rejected = parse_log_file(
        LOG_DIR / "access.log",
        parse_web_line
    )

    print("FRESHCART LOG PARSER")
    print("=" * 45)

    print(f"Authentication records: {len(auth_records)}")
    print(f"Web access records: {len(web_records)}")
    print(f"Total parsed: {len(auth_records) + len(web_records)}")
    print(f"Rejected lines: {auth_rejected + web_rejected}")

    print("\nSample authentication record:")
    if auth_records:
        print(auth_records[0])

    print("\nSample web access record:")
    if web_records:
        print(web_records[0])

    print("=" * 45)


if __name__ == "__main__":
    main()