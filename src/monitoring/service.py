"""
Project ANM - Monitoring Service
Responsible: Thuy Vy
"""

import time
import json
import requests
from src.monitoring.collector import SystemCollector
from src.monitoring.metrics import create_metrics

SERVER_URL = "http://127.0.0.1:5000/api/metrics"

class MonitoringService:
    def __init__(self):
        self.collector = SystemCollector()

    def collect_metrics(self, request_rate):
        system_data = self.collector.collect_system_metrics()

        return create_metrics(
            cpu_usage=system_data["cpu_usage"],
            ram_usage=system_data["ram_usage"],
            network_in=system_data["network_in"],
            network_out=system_data["network_out"],
            request_rate=request_rate
        )

    def send_metrics(self, metrics):
        try:
            response = requests.post(
                SERVER_URL,
                json=metrics,
                timeout=5
            )

            if response.status_code in (200, 201):
                print("\n[SUCCESS] Metrics sent successfully")
                print("Server response:")
                print(json.dumps(
                    response.json(),
                    indent=4,
                    ensure_ascii=False
                ))
                return True

            print("[ERROR] Server rejected metrics")
            print("HTTP Status:", response.status_code)
            print("Response:", response.text)
            return False

        except requests.RequestException as error:
            print("[ERROR] Cannot connect to Flask Server:", error)
            return False

    def run_once(self, request_rate):
        metrics = self.collect_metrics(request_rate)

        print("\n========== COLLECTED SYSTEM METRICS ==========")
        print(json.dumps(
            metrics,
            indent=4,
            ensure_ascii=False
        ))
        print("==============================================")

        return self.send_metrics(metrics)

    def run_forever(self, request_rate_provider, interval=5):
        print("Project ANM - Monitoring Service started")

        while True:
            try:
                request_rate = request_rate_provider()
                self.run_once(request_rate)

            except Exception as error:
                print("[ERROR] Monitoring failed:", error)

            time.sleep(interval)


if __name__ == "__main__":
    service = MonitoringService()

    # Temporary test value.
    # Replace with the real Request Rate source after integration.
    test_request_rate = 0

    print("Starting Monitoring Service...")
    print("Collecting CPU, RAM and Network usage.")

    try:
        while True:
            service.run_once(test_request_rate)
            time.sleep(5)

    except KeyboardInterrupt:
        print("\nMonitoring Service stopped.")
