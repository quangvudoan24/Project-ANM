"""
Project ANM - DoS Detector & Alert Generator (Week 2 - Enhanced)
Responsible: Duc Hoa

Generates standardized alerts (INFO, WARNING, CRITICAL) conforming to alert_schema.py.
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
    SEVERITY_INFO,
    SEVERITY_CRITICAL,
)
from src.detection.analyzer import analyze_metrics

DETECTION_SOURCE = "detection"


def _build_alert(severity, alert_type, message):
    """Tạo bản ghi Alert đúng chuẩn alert_schema.py và kiểm tra hợp lệ."""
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
    Phân tích metrics, nhận diện dấu hiệu DoS và tạo danh sách Alert theo mức độ.

    Returns:
        dict: Gồm overall_severity, is_dos_suspected và danh sách alerts.
    """
    analysis = analyze_metrics(metrics_data)
    alerts = []

    # Trường hợp hệ thống hoàn toàn bình thường -> tạo 1 alert mức INFO
    if not analysis["anomalies"]:
        alerts.append(
            _build_alert(
                severity=SEVERITY_INFO,
                alert_type="SYSTEM_NORMAL",
                message="All traffic and system resource metrics are within normal thresholds",
            )
        )
    else:
        # Tạo alert chi tiết cho từng chỉ số vượt ngưỡng (INFO / WARNING / CRITICAL)
        for anomaly in analysis["anomalies"]:
            alerts.append(
                _build_alert(
                    severity=anomaly["severity"],
                    alert_type=anomaly["type"],
                    message=anomaly["message"],
                )
            )

    # Nếu phát hiện dấu hiệu DoS -> tạo thêm alert tổng hợp mức CRITICAL
    if analysis["is_dos_suspected"]:
        triggered = ", ".join(
            f"{a['metric']}={a['value']}{a['unit']}" for a in analysis["anomalies"]
        )
        alerts.append(
            _build_alert(
                severity=SEVERITY_CRITICAL,
                alert_type="DOS_ATTACK_SUSPECTED",
                message=f"Potential DoS attack detected. Triggered metrics: {triggered}",
            )
        )

    return {
        "overall_severity": analysis["overall_severity"],
        "is_dos_suspected": analysis["is_dos_suspected"],
        "alerts": alerts,
    }