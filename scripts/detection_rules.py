from collections import defaultdict, deque
from datetime import timedelta
from zoneinfo import ZoneInfo


# Detection thresholds
FAILED_LOGIN_THRESHOLD = 5
FAILED_LOGIN_WINDOW = timedelta(minutes=5)

WEB_SCAN_THRESHOLD = 10
WEB_SCAN_WINDOW = timedelta(minutes=1)

BUSINESS_TIMEZONE = ZoneInfo("Asia/Karachi")
ADMIN_START_HOUR = 8
ADMIN_END_HOUR = 18


def create_alert(rule, severity, records, description):
    """Create an alert with its original log evidence."""

    return {
        "rule": rule,
        "severity": severity,
        "source_ip": records[-1]["source_ip"],
        "timestamp": records[-1]["timestamp"],
        "description": description,
        "event_count": len(records),
        "raw_lines": [
            record["raw_line"] for record in records
        ],
    }


def detect_bursts(records, threshold, window,
                  rule, severity, description):
    """Detect repeated events within a rolling time window."""

    events_by_ip = defaultdict(deque)
    alerted_ips = set()
    alerts = []

    for record in sorted(
        records, key=lambda item: item["timestamp"]
    ):
        ip = record["source_ip"]
        timestamp = record["timestamp"]
        recent = events_by_ip[ip]

        # Remove events outside the detection window
        while recent and (
            timestamp - recent[0]["timestamp"] > window
        ):
            recent.popleft()

        # Allow another alert after activity falls below
        # the threshold.
        if len(recent) < threshold:
            alerted_ips.discard(ip)

        recent.append(record)

        if (
            len(recent) >= threshold
            and ip not in alerted_ips
        ):
            alerts.append(
                create_alert(
                    rule,
                    severity,
                    list(recent),
                    description
                )
            )

            alerted_ips.add(ip)

    return alerts


def detect_failed_logins(records):
    """Detect repeated failed authentication attempts."""

    failed = [
        record for record in records
        if record["event_type"] == "authentication"
        and record["result"] == "failed"
    ]

    return detect_bursts(
        failed,
        FAILED_LOGIN_THRESHOLD,
        FAILED_LOGIN_WINDOW,
        "FAILED_LOGIN_BURST",
        "HIGH",
        "Repeated failed authentication attempts "
        "from the same source IP."
    )


def detect_web_scanning(records):
    """Detect repeated HTTP 404 responses."""

    not_found = [
        record for record in records
        if record["event_type"] == "web_access"
        and record["status_code"] == 404
    ]

    return detect_bursts(
        not_found,
        WEB_SCAN_THRESHOLD,
        WEB_SCAN_WINDOW,
        "HTTP_404_SCANNING",
        "MEDIUM",
        "Repeated requests for nonexistent web "
        "resources from the same source IP."
    )


def detect_off_hours_admin(records):
    """Detect successful admin logins outside working hours."""
    alerts = []

    for record in records:
        if record["event_type"] != "authentication":
            continue

        if record["username"].lower() != "admin":
            continue

        if record["result"] != "accepted":
            continue

        local_time = record["timestamp"].astimezone(
            BUSINESS_TIMEZONE
        )
        hour = local_time.hour

        if not ADMIN_START_HOUR <= hour < ADMIN_END_HOUR:
            alerts.append(
                create_alert(
                    "OFF_HOURS_ADMIN_ACCESS",
                    "HIGH",
                    [record],
                    "Successful administrative login "
                    "outside authorized business working hours "
                    "(Asia/Karachi)."
                )
            )

    return alerts


def run_detection_rules(records):
    """Execute all three detection rules."""

    alerts = []

    alerts.extend(detect_failed_logins(records))
    alerts.extend(detect_web_scanning(records))
    alerts.extend(detect_off_hours_admin(records))

    return sorted(
        alerts,
        key=lambda alert: alert["timestamp"]
    )