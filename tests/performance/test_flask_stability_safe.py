import sqlite3
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from src.server import metrics_store
from src.server.app import create_app


TOTAL_REQUESTS = 500


def get_table_count(database_path, table):
    connection = None
    try:
        connection = sqlite3.connect(str(database_path))
        return connection.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]
    except sqlite3.Error:
        return None
    finally:
        if connection is not None:
            connection.close()


def main():
    original_database_path = metrics_store.DATABASE_PATH
    original_database_dir = metrics_store.DATABASE_DIR

    real_metrics_before = get_table_count(
        original_database_path, "metrics"
    )
    real_alerts_before = get_table_count(
        original_database_path, "alerts"
    )

    success_count = 0
    error_count = 0
    status_counts = {}
    response_times = []

    print("===== SAFE FLASK STABILITY TEST =====")
    print(f"Total requests: {TOTAL_REQUESTS}")
    print("Using temporary SQLite database...")
    print("Real project database will not be modified.\n")

    try:
        with tempfile.TemporaryDirectory(
            prefix="anm_flask_stability_"
        ) as temp_dir:

            temp_database = Path(temp_dir) / "metrics_test.db"

            metrics_store.DATABASE_DIR = Path(temp_dir)
            metrics_store.DATABASE_PATH = temp_database

            app = create_app()
            app.config["TESTING"] = True
            client = app.test_client()

            start_test = time.perf_counter()

            for i in range(TOTAL_REQUESTS):
                metrics = {
                    "timestamp": (
                        datetime.now(timezone.utc)
                        + timedelta(microseconds=i)
                    ).isoformat(),
                    "cpu_usage": 30.0 + (i % 40),
                    "ram_usage": 50.0 + (i % 30),
                    "network_in": float(i * 100),
                    "network_out": float(i * 50),
                    "request_rate": float(i % 80)
                }

                start_request = time.perf_counter()

                try:
                    response = client.post(
                        "/api/metrics",
                        json=metrics
                    )

                    elapsed = (
                        time.perf_counter() - start_request
                    ) * 1000

                    status_counts[response.status_code] = (
                        status_counts.get(response.status_code, 0) + 1
                    )

                    if response.status_code == 201:
                        success_count += 1
                        response_times.append(elapsed)
                    else:
                        error_count += 1
                        if error_count <= 5:
                            print(
                                f"Request {i + 1}: "
                                f"HTTP {response.status_code}"
                            )

                except Exception as error:
                    error_count += 1
                    if error_count <= 5:
                        print(f"Request {i + 1} failed: {error}")

            total_time = time.perf_counter() - start_test

            health = client.get("/health")

            temp_metrics_count = get_table_count(
                temp_database, "metrics"
            )
            temp_alerts_count = get_table_count(
                temp_database, "alerts"
            )

            print("\n===== TEST RESULTS =====")
            print(f"Total requests: {TOTAL_REQUESTS}")
            print(f"Successful requests: {success_count}")
            print(f"Failed requests: {error_count}")
            print(f"HTTP status counts: {status_counts}")
            print(f"Temporary metrics records: {temp_metrics_count}")
            print(f"Temporary alerts records: {temp_alerts_count}")
            print(f"Total execution time: {total_time:.3f} seconds")

            if response_times:
                print(
                    "Average response time: "
                    f"{sum(response_times) / len(response_times):.2f} ms"
                )
                print(
                    f"Minimum response time: {min(response_times):.2f} ms"
                )
                print(
                    f"Maximum response time: {max(response_times):.2f} ms"
                )

            print(f"Flask health status: HTTP {health.status_code}")

    finally:
        metrics_store.DATABASE_PATH = original_database_path
        metrics_store.DATABASE_DIR = original_database_dir

    real_metrics_after = get_table_count(
        original_database_path, "metrics"
    )
    real_alerts_after = get_table_count(
        original_database_path, "alerts"
    )

    print("\n===== REAL DATABASE SAFETY CHECK =====")
    print(f"Metrics before: {real_metrics_before}")
    print(f"Metrics after:  {real_metrics_after}")
    print(f"Alerts before:  {real_alerts_before}")
    print(f"Alerts after:   {real_alerts_after}")

    if (
        real_metrics_before == real_metrics_after
        and real_alerts_before == real_alerts_after
    ):
        print("PASS: Real project database was not changed.")
    else:
        print("WARNING: Real database counts changed. Please investigate.")


if __name__ == "__main__":
    main()
