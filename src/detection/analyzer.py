"""
Project ANM - Metrics Analyzer (Week 2 - Enhanced)
Responsible: Duc Hoa

Analyzes Request Rate and system resource metrics using rule-based logic
and classifies overall risk level (INFO, WARNING, CRITICAL).
"""

from src.common.metrics_schema import validate_metrics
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
from src.detection.rules import evaluate_metric

RESOURCE_METRICS = (
    METRIC_CPU_USAGE,
    METRIC_RAM_USAGE,
    METRIC_NETWORK_IN,
    METRIC_NETWORK_OUT,
)


def analyze_metrics(metrics_data):
    """
    Phân tích Request Rate và các chỉ số tài nguyên hệ thống.

    Quy tắc nhận diện DoS (Rule-based):
    - CRITICAL (DoS Suspected):
        + Request Rate ở mức CRITICAL VÀ có ít nhất 1 chỉ số tài nguyên >= WARNING; HOẶC
        + Có từ 2 chỉ số bất kỳ trở lên đạt mức CRITICAL cùng lúc.
    - WARNING: Có ít nhất 1 chỉ số đạt mức WARNING hoặc 1 chỉ số đơn lẻ đạt CRITICAL.
    - INFO: Hệ thống bình thường hoặc chỉ có chỉ số tăng nhẹ ở mức INFO.
    """
    is_valid, error = validate_metrics(metrics_data)
    if not is_valid:
        raise ValueError(f"Invalid metrics data: {error}")

    anomalies = []
    request_rate_eval = evaluate_metric(METRIC_REQUEST_RATE, metrics_data[METRIC_REQUEST_RATE])
    if request_rate_eval:
        anomalies.append(request_rate_eval)

    resource_evals = []
    for metric_name in RESOURCE_METRICS:
        result = evaluate_metric(metric_name, metrics_data[metric_name])
        if result:
            anomalies.append(result)
            resource_evals.append(result)

    critical_count = sum(1 for a in anomalies if a["severity"] == SEVERITY_CRITICAL)
    warning_count = sum(1 for a in anomalies if a["severity"] == SEVERITY_WARNING)

    # Kiểm tra quy tắc DoS
    high_req_with_resource_stress = (
        request_rate_eval is not None
        and request_rate_eval["severity"] == SEVERITY_CRITICAL
        and any(r["severity"] in (SEVERITY_WARNING, SEVERITY_CRITICAL) for r in resource_evals)
    )
    is_dos_suspected = high_req_with_resource_stress or (critical_count >= 2)

    # Phân loại mức độ rủi ro tổng thể của hệ thống
    if is_dos_suspected:
        overall_severity = SEVERITY_CRITICAL
    elif critical_count == 1 or warning_count > 0:
        overall_severity = SEVERITY_WARNING
    else:
        overall_severity = SEVERITY_INFO

    return {
        "timestamp": metrics_data["timestamp"],
        "overall_severity": overall_severity,
        "is_dos_suspected": is_dos_suspected,
        "critical_count": critical_count,
        "warning_count": warning_count,
        "anomalies": anomalies,
    }