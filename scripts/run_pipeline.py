from generate_logs import main as generate_logs
from parser import (
    LOG_DIR,
    parse_auth_line,
    parse_web_line,
    parse_log_file,
)
from detection_rules import run_detection_rules


def display_alerts(alerts):
    """Display detected events and original evidence."""

    for number, alert in enumerate(alerts, start=1):
        print("\n" + "=" * 60)
        print(f"ALERT {number}: {alert['rule']}")
        print("=" * 60)

        print(f"Severity: {alert['severity']}")
        print(f"Source IP: {alert['source_ip']}")
        print(f"Timestamp: {alert['timestamp'].isoformat()}")
        print(f"Description: {alert['description']}")
        print(f"Triggering events: {alert['event_count']}")

        print("\nOriginal triggering log lines:")

        for line in alert["raw_lines"]:
            print(f"  {line}")


def main():
    print("=" * 60)
    print("FRESHCART SECURITY DETECTION PIPELINE")
    print("=" * 60)

    # Stage 1: Generate simulated logs
    print("\nSTAGE 1: LOG GENERATION")
    generate_logs()

    # Stage 2: Parse generated logs
    print("\nSTAGE 2: LOG PARSING")

    auth_records, auth_rejected = parse_log_file(
        LOG_DIR / "auth.log",
        parse_auth_line
    )

    web_records, web_rejected = parse_log_file(
        LOG_DIR / "access.log",
        parse_web_line
    )

    records = auth_records + web_records
    rejected = auth_rejected + web_rejected

    print(f"Authentication records: {len(auth_records)}")
    print(f"Web access records: {len(web_records)}")
    print(f"Total parsed records: {len(records)}")
    print(f"Rejected lines: {rejected}")

    if rejected:
        print("[WARNING] Some log lines could not be parsed.")

    # Stage 3: Execute detection rules
    print("\nSTAGE 3: SECURITY DETECTION")

    alerts = run_detection_rules(records)

    if alerts:
        display_alerts(alerts)
    else:
        print("No suspicious activity detected.")

    # Stage 4: Display execution summary
    print("\n" + "=" * 60)
    print("PIPELINE EXECUTION SUMMARY")
    print("=" * 60)

    print(f"Total parsed records: {len(records)}")
    print(f"Rejected log lines: {rejected}")
    print(f"Detection rules executed: 3")
    print(f"Total alerts: {len(alerts)}")

    high = sum(
        alert["severity"] == "HIGH"
        for alert in alerts
    )

    medium = sum(
        alert["severity"] == "MEDIUM"
        for alert in alerts
    )

    print(f"High severity alerts: {high}")
    print(f"Medium severity alerts: {medium}")

    print("\nAll records are simulated laboratory data.")

    if rejected:
        print("PIPELINE COMPLETED WITH PARSING ERRORS")
        return 1

    print("PIPELINE COMPLETED SUCCESSFULLY")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())