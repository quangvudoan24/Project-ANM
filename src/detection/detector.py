"""
Project ANM - DoS Detector & Alert Generator
Responsible: Duc Hoa

Detects DoS patterns from analysis results and generates
standardized alerts conforming to alert_schema.py.
"""

from datetime import datetime, timezone
import uuid

from src.common.alert_schema import validate_alert
from src.common.constants import (
    ALERT_ID,
    ALERT_TIMESTAMP,
    ALERT_SEVERITY,
    ALERT_TYPE,
    ALERT_MESSAGE,
    ALERT_SOURCE,
    SEVERITY_CRITICAL,
)
from src.detection.analyzer import analyze_metrics

DETECTION_SOURCE = "detection"


def _build_alert(severity, alert_type, message):
    """Tạo một bản ghi cảnh báo đúng chuẩn schema chung."""
    alert = {
        ALERT_ID: f"ALERT-{uuid.uuid4().hex[:6].upper()}",
        ALERT_TIMESTAMP: datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        ALERT_SEVERITY: severity,
        ALERT_TYPE: alert_type,
        ALERT_MESSAGE: message,
        ALERT_SOURCE: DETECTION_SOURCE,
    }

    is_valid, error = validate_alert(alert)
    if not is_valid:
        raise ValueError(f"Generated invalid alert: {error}")

    return alert


def detect_dos(metrics_data):
    """
    Chạy quy trình phát hiện DoS và trả về danh sách cảnh báo chuẩn.

    Args:
        metrics_data (dict): Dữ liệu metrics từ module Monitoring.

    Returns:
        dict: Gồm trạng thái phát hiện DoS và danh sách alerts.
    """
    analysis = analyze_metrics(metrics_data)
    alerts = []

    # 1. Tạo cảnh báo cho từng chỉ số vượt ngưỡng
    for anomaly in analysis["anomalies"]:
        alerts.append(
            _build_alert(
                severity=anomaly["severity"],
                alert_type=anomaly["type"],
                message=anomaly["message"],
            )
        )

    # 2. Nếu có >= 2 chỉ số CRITICAL -> Tạo thêm cảnh báo tổng hợp DoS
    if analysis["is_dos_suspected"]:
        triggered = ", ".join(a["metric"] for a in analysis["anomalies"])
        alerts.append(
            _build_alert(
                severity=SEVERITY_CRITICAL,
                alert_type="DOS_ATTACK_SUSPECTED",
                message=f"Potential DoS detected based on multiple anomalies: {triggered}",
            )
        )

    return {
        "is_dos_suspected": analysis["is_dos_suspected"],
        "alerts": alerts,
    }


if __name__ == "__main__":
    # Kiểm thử nhanh luồng Detection bằng dữ liệu mẫu mô phỏng quá tải
    sample_metrics = {
        "timestamp": "2026-12-21T05:30:00Z",
        "cpu_usage": 92.5,
        "ram_usage": 68.0,
        "network_in": 12_000_000,
        "network_out": 850_000,
        "request_rate": 220,
    }

    result = detect_dos(sample_metrics)
    print(f"DoS Suspected: {result['is_dos_suspected']}")
    for item in result["alerts"]:
        print(item)