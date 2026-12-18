
"""
Project ANM - Metrics Schema
Responsible: Quang Vu

Defines the common structure and validation
for system and network metrics.
"""

from datetime import datetime, timezone


REQUIRED_METRIC_FIELDS = (
    "timestamp",
    "cpu_usage",
    "ram_usage",
    "network_in",
    "network_out",
    "request_rate",
)


def validate_metrics(data):
    """
    Validate metrics data against the common schema.

    Returns:
        tuple: (is_valid, error_message)
    """

    if not isinstance(data, dict):
        return False, "Metrics data must be a dictionary"

    missing_fields = [
        field for field in REQUIRED_METRIC_FIELDS
        if field not in data
    ]

    if missing_fields:
        return False, f"Missing fields: {', '.join(missing_fields)}"

    # Validate ISO 8601 timestamp
    try:
        timestamp = datetime.fromisoformat(
            data["timestamp"].replace("Z", "+00:00")
        )

        if timestamp.tzinfo is None:
            return False, "Timestamp must include timezone information"

    except (ValueError, AttributeError, TypeError):
        return False, "Invalid ISO 8601 timestamp"

    # Validate numeric metrics
    numeric_fields = (
        "cpu_usage",
        "ram_usage",
        "network_in",
        "network_out",
        "request_rate",
    )

    for field in numeric_fields:
        value = data[field]

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return False, f"{field} must be numeric"

        if value < 0:
            return False, f"{field} must not be negative"

    # Validate percentage values
    for field in ("cpu_usage", "ram_usage"):
        if data[field] > 100:
            return False, f"{field} must be between 0 and 100"

    return True, None
