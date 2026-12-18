
"""
Project ANM - Alert Schema
Responsible: Quang Vu

Defines the common structure and validation
for system security alerts.
"""

from datetime import datetime


REQUIRED_ALERT_FIELDS = (
    "alert_id",
    "timestamp",
    "severity",
    "type",
    "message",
    "source",
)

VALID_SEVERITIES = (
    "INFO",
    "WARNING",
    "CRITICAL",
)


def validate_alert(data):
    """
    Validate alert data against the common schema.

    Returns:
        tuple: (is_valid, error_message)
    """

    if not isinstance(data, dict):
        return False, "Alert data must be a dictionary"

    missing_fields = [
        field for field in REQUIRED_ALERT_FIELDS
        if field not in data
    ]

    if missing_fields:
        return False, f"Missing fields: {', '.join(missing_fields)}"

    # Validate required text fields
    for field in (
        "alert_id",
        "timestamp",
        "severity",
        "type",
        "message",
        "source",
    ):
        if not isinstance(data[field], str) or not data[field].strip():
            return False, f"{field} must be a non-empty string"

    # Validate ISO 8601 timestamp
    try:
        timestamp = datetime.fromisoformat(
            data["timestamp"].replace("Z", "+00:00")
        )

        if timestamp.tzinfo is None:
            return False, "Timestamp must include timezone information"

    except (ValueError, AttributeError, TypeError):
        return False, "Invalid ISO 8601 timestamp"

    # Validate severity
    if data["severity"] not in VALID_SEVERITIES:
        return False, (
            f"Invalid severity. Allowed values: "
            f"{', '.join(VALID_SEVERITIES)}"
        )

    return True, None
