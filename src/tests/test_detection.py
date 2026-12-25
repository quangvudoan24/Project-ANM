"""
Project ANM - Unit Tests for Detection Module
Responsible: Duc Hoa
"""

import unittest
from src.detection.detector import detect_dos
from src.common.alert_schema import validate_alert
from src.common.constants import (
    SEVERITY_INFO,
    SEVERITY_WARNING,
    SEVERITY_CRITICAL,
)


class TestDoSDetection(unittest.TestCase):
    def test_normal_traffic_returns_info(self):
        """Kịch bản 1: Dữ liệu hoàn toàn bình thường -> mức INFO, không phải DoS."""
        normal_metrics = {
            "timestamp": "2026-12-21T08:00:00Z",
            "cpu_usage": 25.0,
            "ram_usage": 40.0,
            "network_in": 500_000,
            "network_out": 300_000,
            "request_rate": 30,
        }
        result = detect_dos(normal_metrics)
        self.assertFalse(result["is_dos_suspected"])
        self.assertEqual(result["overall_severity"], SEVERITY_INFO)
        self.assertEqual(result["alerts"][0]["type"], "SYSTEM_NORMAL")

    def test_elevated_traffic_returns_info_alert(self):
        """Kịch bản 2: Lưu lượng tăng nhẹ ở mức INFO -> cảnh báo INFO, chưa phải DoS."""
        elevated_metrics = {
            "timestamp": "2026-12-21T08:05:00Z",
            "cpu_usage": 55.0,
            "ram_usage": 45.0,
            "network_in": 1_000_000,
            "network_out": 500_000,
            "request_rate": 70,
        }
        result = detect_dos(elevated_metrics)
        self.assertFalse(result["is_dos_suspected"])
        self.assertEqual(result["overall_severity"], SEVERITY_INFO)
        self.assertTrue(all(a["severity"] == SEVERITY_INFO for a in result["alerts"]))

    def test_warning_traffic_returns_warning(self):
        """Kịch bản 3: Request Rate tăng bất thường ở mức WARNING -> mức WARNING."""
        warning_metrics = {
            "timestamp": "2026-12-21T08:10:00Z",
            "cpu_usage": 75.0,
            "ram_usage": 50.0,
            "network_in": 1_500_000,
            "network_out": 600_000,
            "request_rate": 120,
        }
        result = detect_dos(warning_metrics)
        self.assertFalse(result["is_dos_suspected"])
        self.assertEqual(result["overall_severity"], SEVERITY_WARNING)

    def test_dos_attack_returns_critical(self):
        """Kịch bản 4: Tấn công DoS (Request Rate cao + CPU/Network quá tải) -> CRITICAL."""
        dos_metrics = {
            "timestamp": "2026-12-21T08:15:00Z",
            "cpu_usage": 92.5,
            "ram_usage": 80.0,
            "network_in": 12_000_000,
            "network_out": 900_000,
            "request_rate": 250,
        }
        result = detect_dos(dos_metrics)
        self.assertTrue(result["is_dos_suspected"])
        self.assertEqual(result["overall_severity"], SEVERITY_CRITICAL)

        alert_types = [a["type"] for a in result["alerts"]]
        self.assertIn("DOS_ATTACK_SUSPECTED", alert_types)

        # Kiểm tra mọi alert sinh ra đều đúng chuẩn alert_schema.py
        for alert in result["alerts"]:
            is_valid, err = validate_alert(alert)
            self.assertTrue(is_valid, f"Alert không hợp lệ: {err}")

    def test_invalid_metrics_raises_error(self):
        """Kịch bản 5: Dữ liệu đầu vào sai schema -> báo lỗi ValueError."""
        invalid_metrics = {"cpu_usage": -10}
        with self.assertRaises(ValueError):
            detect_dos(invalid_metrics)


if __name__ == "__main__":
    unittest.main()