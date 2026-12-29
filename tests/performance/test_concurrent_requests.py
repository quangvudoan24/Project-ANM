
import requests
import time
import statistics
from concurrent.futures import ThreadPoolExecutor, as_completed

URL = "http://127.0.0.1:8080/health"

TOTAL_REQUESTS = 100
CONCURRENT_USERS = 20


def send_request():
    start = time.perf_counter()

    try:
        response = requests.get(URL, timeout=10)
        elapsed = (time.perf_counter() - start) * 1000

        return {
            "status": response.status_code,
            "time_ms": elapsed,
            "error": None
        }

    except requests.RequestException as error:
        elapsed = (time.perf_counter() - start) * 1000

        return {
            "status": "ERROR",
            "time_ms": elapsed,
            "error": str(error)
        }


def main():
    results = []

    print("Starting concurrent request test...")
    print(f"Target: {URL}")
    print(f"Total requests: {TOTAL_REQUESTS}")
    print(f"Concurrent workers: {CONCURRENT_USERS}")

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=CONCURRENT_USERS) as executor:
        futures = [
            executor.submit(send_request)
            for _ in range(TOTAL_REQUESTS)
        ]

        for future in as_completed(futures):
            results.append(future.result())

    total_time = time.perf_counter() - start

    successful = sum(r["status"] == 200 for r in results)
    rate_limited = sum(r["status"] == 429 for r in results)
    errors = sum(r["status"] == "ERROR" for r in results)

    response_times = [r["time_ms"] for r in results]

    print("\n===== PERFORMANCE TEST RESULTS =====")
    print(f"Total requests: {TOTAL_REQUESTS}")
    print(f"Successful (200): {successful}")
    print(f"Rate limited (429): {rate_limited}")
    print(f"Other errors: {TOTAL_REQUESTS - successful - rate_limited - errors}")
    print(f"Connection errors: {errors}")
    print(f"Total execution time: {total_time:.3f} seconds")
    print(f"Average response time: {statistics.mean(response_times):.2f} ms")
    print(f"Minimum response time: {min(response_times):.2f} ms")
    print(f"Maximum response time: {max(response_times):.2f} ms")
    print(f"Throughput: {TOTAL_REQUESTS / total_time:.2f} requests/second")


if __name__ == "__main__":
    main()
