"""
Project ANM - Common Schema Tests
Responsible: Quang Vu
"""

import pytest

from src.common.metrics_schema import validate_metrics
from src.common.alert_schema import validate_alert


@pytest.fixture
def valid_metrics():
    return {
        "timestamp": "2026-12-18T04:45:53+00:00",
        "cpu_usage": 45.5,
        "ram_usage": 60.2,
        "network_in": 1200,
        "network_out": 850,
        "request_rate": 150,
    }


@pytest.fixture
def valid_alert():
    return {
        "alert_id": "ALERT-001",
        "timestamp": "2026-12-18T04:45:53+00:00",
        "severity": "WARNING",
        "type": "HIGH_REQUEST_RATE",
        "message": "Request rate exceeds configured threshold",
        "source": "detection",
    }


def test_valid_metrics(valid_metrics):
    is_valid, error = validate_metrics(valid_metrics)

    assert is_valid is True
    assert error is None


def test_metrics_must_be_dictionary():
    is_valid, error = validate_metrics([])

    assert is_valid is False
    assert error == "Metrics data must be a dictionary"


def test_metrics_missing_required_field(valid_metrics):
    del valid_metrics["cpu_usage"]

    is_valid, error = validate_metrics(valid_metrics)

    assert is_valid is False
    assert "cpu_usage" in error


def test_metrics_invalid_timestamp(valid_metrics):
    valid_metrics["timestamp"] = "invalid-timestamp"

    is_valid, error = validate_metrics(valid_metrics)

    assert is_valid is False
    assert error == "Invalid ISO 8601 timestamp"


def test_metrics_timestamp_requires_timezone(valid_metrics):
    valid_metrics["timestamp"] = "2026-12-18T04:45:53"

    is_valid, error = validate_metrics(valid_metrics)

    assert is_valid is False
    assert error == "Timestamp must include timezone information"


@pytest.mark.parametrize(
    "field",
    ["cpu_usage", "ram_usage", "network_in", "network_out", "request_rate"],
)
def test_metrics_reject_non_numeric_values(valid_metrics, field):
    valid_metrics[field] = "invalid"

    is_valid, error = validate_metrics(valid_metrics)

    assert is_valid is False
    assert f"{field} must be numeric" == error


def test_metrics_reject_boolean_values(valid_metrics):
    valid_metrics["cpu_usage"] = True

    is_valid, error = validate_metrics(valid_metrics)

    assert is_valid is False
    assert error == "cpu_usage must be numeric"


@pytest.mark.parametrize(
    "field",
    ["cpu_usage", "ram_usage", "network_in", "network_out", "request_rate"],
)
def test_metrics_reject_negative_values(valid_metrics, field):
    valid_metrics[field] = -1

    is_valid, error = validate_metrics(valid_metrics)

    assert is_valid is False
    assert error == f"{field} must not be negative"


@pytest.mark.parametrize(
    "field",
    ["cpu_usage", "ram_usage"],
)
def test_metrics_reject_percentage_over_100(valid_metrics, field):
    valid_metrics[field] = 101

    is_valid, error = validate_metrics(valid_metrics)

    assert is_valid is False
    assert error == f"{field} must be between 0 and 100"


def test_metrics_accept_boundary_values(valid_metrics):
    valid_metrics["cpu_usage"] = 0
    valid_metrics["ram_usage"] = 100

    is_valid, error = validate_metrics(valid_metrics)

    assert is_valid is True
    assert error is None


def test_valid_alert(valid_alert):
    is_valid, error = validate_alert(valid_alert)

    assert is_valid is True
    assert error is None


def test_alert_must_be_dictionary():
    is_valid, error = validate_alert([])

    assert is_valid is False
    assert error == "Alert data must be a dictionary"


def test_alert_missing_required_field(valid_alert):
    del valid_alert["severity"]

    is_valid, error = validate_alert(valid_alert)

    assert is_valid is False
    assert "severity" in error


@pytest.mark.parametrize(
    "severity",
    ["INFO", "WARNING", "CRITICAL"],
)
def test_alert_accepts_valid_severities(valid_alert, severity):
    valid_alert["severity"] = severity

    is_valid, error = validate_alert(valid_alert)

    assert is_valid is True
    assert error is None


def test_alert_rejects_invalid_severity(valid_alert):
    valid_alert["severity"] = "UNKNOWN"

    is_valid, error = validate_alert(valid_alert)

    assert is_valid is False
    assert "Invalid severity" in error


def test_alert_rejects_invalid_timestamp(valid_alert):
    valid_alert["timestamp"] = "invalid-timestamp"

    is_valid, error = validate_alert(valid_alert)

    assert is_valid is False
    assert error == "Invalid ISO 8601 timestamp"


def test_alert_timestamp_requires_timezone(valid_alert):
    valid_alert["timestamp"] = "2026-12-18T04:45:53"

    is_valid, error = validate_alert(valid_alert)

    assert is_valid is False
    assert error == "Timestamp must include timezone information"


@pytest.mark.parametrize(
    "field",
    ["alert_id", "timestamp", "severity", "type", "message", "source"],
)
def test_alert_rejects_empty_text_fields(valid_alert, field):
    valid_alert[field] = "   "

    is_valid, error = validate_alert(valid_alert)

    assert is_valid is False
    assert error == f"{field} must be a non-empty string"


def test_alert_rejects_non_string_fields(valid_alert):
    valid_alert["message"] = 123

    is_valid, error = validate_alert(valid_alert)

    assert is_valid is False
    assert error == "message must be a non-empty string"
