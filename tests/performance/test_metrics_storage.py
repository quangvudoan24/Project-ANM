
import sqlite3
import tempfile
import time
import sys
from pathlib import Path
from datetime import datetime, timedelta

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from src.server import metrics_store


TOTAL_METRICS = 1000


def main():
    print("===== METRICS STORAGE TEST =====")
    print(f"Total records to insert: {TOTAL_METRICS}")

    with tempfile.TemporaryDirectory() as temp_dir:
        original_dir = metrics_store.DATABASE_DIR
        original_path = metrics_store.DATABASE_PATH

        try:
            metrics_store.DATABASE_DIR = Path(temp_dir)
            metrics_store.DATABASE_PATH = (
                metrics_store.DATABASE_DIR / "test_metrics.db"
            )

            metrics_store.initialize_store()

            # Insert test records
            start = time.perf_counter()

            for i in range(TOTAL_METRICS):
                metrics = {
                    "timestamp": (
                        datetime.now() + timedelta(microseconds=i)
                    ).isoformat(),
                    "cpu_usage": 20.0 + (i % 60),
                    "ram_usage": 40.0 + (i % 50),
                    "network_in": float(i * 100),
                    "network_out": float(i * 50),
                    "request_rate": float(i % 100)
                }

                metrics_store.save_metrics(metrics)

            write_time = time.perf_counter() - start

            # Verify database record count
            connection = sqlite3.connect(metrics_store.DATABASE_PATH)

            try:
                count = connection.execute(
                    "SELECT COUNT(*) FROM metrics"
                ).fetchone()[0]
            finally:
                connection.close()

            # Retrieve 1000 records
            start = time.perf_counter()
            records = metrics_store.get_metrics(limit=1000)
            read_time = time.perf_counter() - start

            # Retrieve latest record
            start = time.perf_counter()
            latest = metrics_store.get_latest_metrics()
            latest_time = time.perf_counter() - start

            print("\n===== RESULTS =====")
            print(f"Expected records: {TOTAL_METRICS}")
            print(f"Actual records: {count}")
            print(f"Retrieved records: {len(records)}")
            print(f"Write time: {write_time:.3f} seconds")
            print(
                f"Average write time: "
                f"{write_time / TOTAL_METRICS * 1000:.3f} ms/record"
            )
            print(f"Read 1000 records: {read_time * 1000:.3f} ms")
            print(f"Read latest record: {latest_time * 1000:.3f} ms")
            print(f"Latest record exists: {latest is not None}")

            passed = (
                count == TOTAL_METRICS
                and len(records) == TOTAL_METRICS
                and latest is not None
            )

            print("\nRESULT:", "PASS" if passed else "FAIL")

        finally:
            metrics_store.DATABASE_DIR = original_dir
            metrics_store.DATABASE_PATH = original_path


if __name__ == "__main__":
    main()
