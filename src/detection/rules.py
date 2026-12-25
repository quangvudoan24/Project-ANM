"""
Project ANM - DoS Detection Rules (Week 2 - Enhanced)
Responsible: Duc Hoa

Defines 3-level threshold rules (INFO, WARNING, CRITICAL) for
Request Rate and system resource metrics.
"""

from src.common.constants import (
    METRIC_CPU_USAGE,
    METRIC_RAM_USAGE,
    METRIC_NETWORK_IN,
    METRIC_NETWORK_OUT,
    METRIC_REQUEST_RATE,
    SEVERITY_INFO,
    SEVERITY_WARNING,
    SEVERITY_CRITICAL,
)

# Bộ quy tắc phân loại 3 mức độ: INFO (bắt đầu tăng), WARNING (bất thường), CRITICAL (nguy hiểm)
DETECTION_RULES = {
    METRIC_REQUEST_RATE: {
        "info": 60.0,         # req/s
        "warning": 100.0,     # req/s
        "critical": 150.0,    # req/s
        "unit": "req/s",
        "type": "HIGH_REQUEST_RATE",
        "message": "HTTP request rate is elevated",
    },
    METRIC_CPU_USAGE: {
        "info": 50.0,         # %
        "warning": 70.0,      # %
        "critical": 85.0,     # %
        "unit": "%",
        "type": "HIGH_CPU_USAGE",
        "message": "CPU usage is elevated",
    },
    METRIC_RAM_USAGE: {
        "info": 60.0,         # %
        "warning": 75.0,      # %
        "critical": 90.0,     # %
        "unit": "%",
        "type": "HIGH_RAM_USAGE",
        "message": "RAM usage is elevated",
    },
    METRIC_NETWORK_IN: {
        "info": 2_000_000,      # 2 MB/s
        "warning": 5_000_000,   # 5 MB/s
        "critical": 10_000_000, # 10 MB/s
        "unit": "bytes/s",
        "type": "HIGH_NETWORK_IN",
        "message": "Inbound network traffic is elevated",
    },
    METRIC_NETWORK_OUT: {
        "info": 2_000_000,      # 2 MB/s
        "warning": 5_000_000,   # 5 MB/s
        "critical": 10_000_000, # 10 MB/s
        "unit": "bytes/s",
        "type": "HIGH_NETWORK_OUT",
        "message": "Outbound network traffic is elevated",
    },
}


def evaluate_metric(metric_name, value):
    """
    Đánh giá một chỉ số metric theo 3 mức độ: INFO, WARNING, CRITICAL.

    Returns:
        dict | None: Thông tin chi tiết nếu đạt từ mức INFO trở lên, ngược lại trả về None.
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
    elif value >= rule["info"]:
        severity = SEVERITY_INFO
        threshold = rule["info"]
    else:
        return None

    return {
        "metric": metric_name,
        "value": value,
        "threshold": threshold,
        "unit": rule["unit"],
        "severity": severity,
        "type": rule["type"],
        "message": f"{rule['message']} ({value} {rule['unit']} >= {threshold} {rule['unit']})",
    }