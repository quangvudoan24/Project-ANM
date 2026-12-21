"""
Project ANM - DoS Detection Rules
Responsible: Duc Hoa

Defines initial threshold rules for detecting abnormal traffic
and resource exhaustion (DoS).
"""

from src.common.constants import (
    METRIC_CPU_USAGE,
    METRIC_RAM_USAGE,
    METRIC_NETWORK_IN,
    METRIC_NETWORK_OUT,
    METRIC_REQUEST_RATE,
    SEVERITY_WARNING,
    SEVERITY_CRITICAL,
)

# Ngưỡng phát hiện DoS ban đầu 
DETECTION_RULES = {
    METRIC_REQUEST_RATE: {
        "warning": 100.0,     # requests/second
        "critical": 150.0,    # requests/second
        "type": "HIGH_REQUEST_RATE",
        "message": "Request rate exceeds configured threshold",
    },
    METRIC_CPU_USAGE: {
        "warning": 70.0,      # %
        "critical": 85.0,     # %
        "type": "HIGH_CPU_USAGE",
        "message": "CPU usage exceeds configured threshold",
    },
    METRIC_RAM_USAGE: {
        "warning": 75.0,      # %
        "critical": 90.0,     # %
        "type": "HIGH_RAM_USAGE",
        "message": "RAM usage exceeds configured threshold",
    },
    METRIC_NETWORK_IN: {
        "warning": 5_000_000,   # 5 MB/s (byte/giây)
        "critical": 10_000_000, # 10 MB/s (byte/giây)
        "type": "HIGH_NETWORK_IN",
        "message": "Inbound network traffic exceeds configured threshold",
    },
    METRIC_NETWORK_OUT: {
        "warning": 5_000_000,   # 5 MB/s (byte/giây)
        "critical": 10_000_000, # 10 MB/s (byte/giây)
        "type": "HIGH_NETWORK_OUT",
        "message": "Outbound network traffic exceeds configured threshold",
    },
}


def evaluate_metric(metric_name, value):
    """
    Đánh giá một chỉ số metric so với quy tắc ngưỡng.

    Returns:
        dict | None: Thông tin vi phạm nếu vượt ngưỡng, ngược lại trả về None.
    """
    rule = DETECTION_RULES.get(metric_name)
    if not rule:
        return None

    if value >= rule["critical"]:
        severity = SEVERITY_CRITICAL
        threshold = rule["critical"]
    elif value >= rule["warning"]:
        severity = SEVERITY_WARNING
        threshold = rule["warning"]
    else:
        return None

    return {
        "metric": metric_name,
        "value": value,
        "threshold": threshold,
        "severity": severity,
        "type": rule["type"],
        "message": f"{rule['message']} ({value} >= {threshold})",
    }