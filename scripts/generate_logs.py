from pathlib import Path
from datetime import datetime, timedelta

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"


def generate_auth_logs():
    """Generate simulated Linux authentication logs."""

    logs = [
        "2026-12-10T09:00:00+00:00 freshcart sshd[1001]: Accepted password for employee from 192.0.2.10 port 51001 ssh2",
        "2026-12-10T09:05:00+00:00 freshcart sshd[1002]: Failed password for employee from 192.0.2.10 port 51002 ssh2",
        "2026-12-10T10:00:00+00:00 freshcart sshd[1003]: Accepted password for admin from 192.0.2.20 port 51003 ssh2",
    ]

    # Simulated failed-login burst
    start = datetime.fromisoformat(
        "2026-12-10T11:00:00+00:00"
    )

    for i in range(6):
        timestamp = start + timedelta(seconds=i * 30)

        logs.append(
            f"{timestamp.isoformat()} freshcart "
            f"sshd[{2000 + i}]: Failed password "
            f"for admin from 198.51.100.25 "
            f"port {52000 + i} ssh2"
        )

    # Simulated off-hours administrative access
    logs.append(
        "2026-12-10T23:30:00+00:00 freshcart "
        "sshd[3001]: Accepted password for admin "
        "from 203.0.113.50 port 53001 ssh2"
    )

    return logs


def generate_web_logs():
    """Generate simulated web access logs."""

    logs = [
        '192.0.2.10 - - [10/Dec/2026:09:00:00 +0000] "GET / HTTP/1.1" 200 1024',
        '192.0.2.10 - - [10/Dec/2026:09:01:00 +0000] "GET /products HTTP/1.1" 200 2048',
        '192.0.2.20 - - [10/Dec/2026:09:02:00 +0000] "GET /missing HTTP/1.1" 404 128',
    ]

    # Simulated repeated HTTP 404 requests
    start = datetime.fromisoformat(
        "2026-12-10T12:00:00+00:00"
    )

    for i in range(12):
        timestamp = start + timedelta(seconds=i * 4)
        formatted = timestamp.strftime(
            "%d/%b/%Y:%H:%M:%S %z"
        )

        logs.append(
            f'198.51.100.40 - - [{formatted}] '
            f'"GET /unknown-page-{i + 1} HTTP/1.1" '
            f'404 128'
        )

    return logs


def write_logs(filename, records):
    """Write generated records to a local log file."""

    path = LOG_DIR / filename

    path.write_text(
        "\n".join(records) + "\n",
        encoding="utf-8"
    )

    print(f"[GENERATED] {filename}: {len(records)} records")


def main():
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    print("FRESHCART SIMULATED LOG GENERATOR")
    print("=" * 45)

    write_logs("auth.log", generate_auth_logs())
    write_logs("access.log", generate_web_logs())

    print("=" * 45)
    print("Sample log generation completed.")
    print("All records are fictional laboratory data.")


if __name__ == "__main__":
    main()