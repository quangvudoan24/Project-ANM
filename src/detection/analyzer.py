"""
Project ANM - Metrics Analyzer
Responsible: Duc Hoa

Validates incoming metrics and analyzes them against detection rules.
"""

from src.common.metrics_schema import validate_metrics
from src.common.constants import (
    METRIC_CPU_USAGE,
    METRIC_RAM_USAGE,
    METRIC_NETWORK_IN,
    METRIC_NETWORK_OUT,
    METRIC_REQUEST_RATE,
    SEVERITY_CRITICAL,
)
from src.detection.rules import evaluate_metric

ANALYZED_METRICS = (
    METRIC_REQUEST_RATE,
    METRIC_CPU_USAGE,
    METRIC_RAM_USAGE,
    METRIC_NETWORK_IN,
    METRIC_NETWORK_OUT,
)


def analyze_metrics(metrics_data):
    """
    Phân tích dữ liệu metrics theo schema chung.

    Args:
        metrics_data (dict): Dữ liệu metrics theo metrics_schema.py

    Returns:
        dict: Kết quả phân tích gồm danh sách bất thường và cờ nghi ngờ DoS.
    """
    is_valid, error = validate_metrics(metrics_data)
    if not is_valid:
        raise ValueError(f"Invalid metrics data: {error}")

    anomalies = []
    critical_count = 0

    for metric_name in ANALYZED_METRICS:
        result = evaluate_metric(metric_name, metrics_data[metric_name])
        if result:
            anomalies.append(result)
            if result["severity"] == SEVERITY_CRITICAL:
                critical_count += 1

    # Quy tắc kết hợp: >= 2 chỉ số đạt mức CRITICAL cùng lúc -> Nghi ngờ DoS
    is_dos_suspected = critical_count >= 2

    return {
        "timestamp": metrics_data["timestamp"],
        "is_anomaly": len(anomalies) > 0,
        "is_dos_suspected": is_dos_suspected,
        "critical_count": critical_count,
        "anomalies": anomalies,
    }