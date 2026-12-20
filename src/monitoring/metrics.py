"""
Project ANM - Metrics Data Formatter
Responsible: Thuy Vy
"""

from datetime import datetime, timezone
import math

def create_metrics(
    cpu_usage,
    ram_usage,
    network_in,
    network_out,
    request_rate
):
    """
    Create and normalize metrics data
    following the Project ANM Common Schema.
    """
    # Collect raw metric values
    raw_metrics = {
        "cpu_usage": cpu_usage,
        "ram_usage": ram_usage,
        "network_in": network_in,
        "network_out": network_out,
        "request_rate": request_rate
    }

    metrics = {}

    # Validate and normalize numeric fields
    for field, value in raw_metrics.items():

        # Reject Boolean values
        if isinstance(value, bool):
            raise ValueError(
                f"{field} must be numeric, not boolean"
            )

        # Only accept numeric values
        if not isinstance(value, (int, float)):
            raise ValueError(
                f"{field} must be a number"
            )

        value = float(value)

        # Reject NaN and Infinity
        if not math.isfinite(value):
            raise ValueError(
                f"{field} must be a finite number"
            )

        # Reject negative values
        if value < 0:
            raise ValueError(
                f"{field} must not be negative"
            )

        metrics[field] = value

    # Validate CPU usage
    if metrics["cpu_usage"] > 100:
        raise ValueError(
            "CPU usage must be between 0 and 100"
        )

    # Validate RAM usage
    if metrics["ram_usage"] > 100:
        raise ValueError(
            "RAM usage must be between 0 and 100"
        )

    # Generate UTC timestamp in ISO 8601 format
    metrics["timestamp"] = (
        datetime.now(timezone.utc).isoformat()
    )

    # Return normalized metrics
    return {
        "timestamp": metrics["timestamp"],
        "cpu_usage": metrics["cpu_usage"],
        "ram_usage": metrics["ram_usage"],
        "network_in": metrics["network_in"],
        "network_out": metrics["network_out"],
        "request_rate": metrics["request_rate"]
    }
