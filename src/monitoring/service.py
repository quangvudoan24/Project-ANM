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
REQUEST_COUNT_URL = "http://127.0.0.1:5000/api/request-count"
COLLECTION_INTERVAL = 5


class MonitoringService:
    def __init__(self):
        self.collector = SystemCollector()
        self.connection_status = "UNKNOWN"

    def check_connection(self, connected):
        status = "CONNECTED" if connected else "DISCONNECTED"
        if self.connection_status != status:
            self.connection_status = status
            print(f"[CONNECTION] {status}")

    def get_total_requests(self):
        """Get cumulative HTTP request count from Flask Server."""
        try:
            response = requests.get(
                REQUEST_COUNT_URL,
                timeout=5
            )
            response.raise_for_status()
            self.check_connection(True)
            data = response.json()
            return data["total_requests"]
        except requests.RequestException:
            self.check_connection(False)
            raise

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
            response.raise_for_status()
            if response.status_code in (200, 201):
                self.check_connection(True)
                print("[SUCCESS] Metrics sent successfully")
                return True
            print("[ERROR] Server rejected metrics")
            print("HTTP Status:", response.status_code)
            print("Response:", response.text)
            return False
        except requests.RequestException as error:
            self.check_connection(False)
            print("[ERROR] Cannot connect to Flask Server:", error)
            return False

    def run_once(self):
        total_requests = self.get_total_requests()
        request_rate = self.collector.get_request_rate(
            total_requests
        )
        metrics = self.collect_metrics(request_rate)
        print("\n========== COLLECTED SYSTEM METRICS ==========")
        print(json.dumps(
            metrics,
            indent=4,
            ensure_ascii=False
        ))
        print("==============================================")
        return self.send_metrics(metrics)

    def run_forever(self):
        print("Project ANM - Monitoring Service started")
        print("Collection interval:", COLLECTION_INTERVAL, "seconds")
        while True:
            start_time = time.monotonic()
            try:
                self.run_once()
            except Exception as error:
                print("[ERROR] Monitoring failed:", error)
            elapsed = time.monotonic() - start_time
            sleep_time = max(0, COLLECTION_INTERVAL - elapsed)
            time.sleep(sleep_time)

if __name__ == "__main__":
    service = MonitoringService()
    try:
        service.run_forever()
    except KeyboardInterrupt:
        print("\nMonitoring Service stopped.")
