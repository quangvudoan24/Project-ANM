
import requests
import time
import statistics

URLS = {
    "Flask": "http://127.0.0.1:5000/api/metrics/latest",
    "Nginx": "http://127.0.0.1:8080/api/metrics/latest"
}

TOTAL_REQUESTS = 30
DELAY_SECONDS = 0.2


def test_api(name, url):
    times = []
    status_counts = {}

    print(f"\nTesting {name}...")

    for _ in range(TOTAL_REQUESTS):
        start = time.perf_counter()

        try:
            response = requests.get(url, timeout=10)
            elapsed = (time.perf_counter() - start) * 1000

            status_counts[response.status_code] = (
                status_counts.get(response.status_code, 0) + 1
            )

            if response.status_code == 200:
                times.append(elapsed)

        except requests.RequestException:
            status_counts["ERROR"] = status_counts.get("ERROR", 0) + 1

        time.sleep(DELAY_SECONDS)

    print(f"Total requests: {TOTAL_REQUESTS}")
    print(f"Status counts: {status_counts}")

    if times:
        print(f"Successful requests: {len(times)}")
        print(f"Average: {statistics.mean(times):.2f} ms")
        print(f"Minimum: {min(times):.2f} ms")
        print(f"Maximum: {max(times):.2f} ms")
    else:
        print("No successful requests.")


for name, url in URLS.items():
    test_api(name, url)
