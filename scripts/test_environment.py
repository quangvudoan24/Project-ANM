"""
Project ANM - Environment Validation
Responsible: Quang Vu
"""

import importlib
import sys
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

REQUIRED_PACKAGES = {
    "flask": "flask",
    "prometheus_client": "prometheus-client",
    "psutil": "psutil",
    "dotenv": "python-dotenv",
    "requests": "requests",
    "pytest": "pytest",
}

REQUIRED_PATHS = [
    "config/settings.py",
    "src/server/app.py",
    "src/server/routes.py",
    "src/server/metrics_store.py",
    "src/common/constants.py",
    "src/common/metrics_schema.py",
    "src/common/alert_schema.py",
    "config/prometheus/prometheus.yml",
    "config/nginx/nginx.conf",
]


def check_environment():
    """Check Python, dependencies, project files and Flask import."""

    failed = False

    print("=" * 55)
    print("PROJECT ANM - ENVIRONMENT CHECK")
    print("=" * 55)

    print(f"\nPython version: {sys.version.split()[0]}")

    if sys.version_info < (3, 10):
        print("[FAIL] Python 3.10 or newer is required")
        failed = True
    else:
        print("[OK] Python version")

    print("\nChecking dependencies:")

    for module_name, package_name in REQUIRED_PACKAGES.items():
        try:
            importlib.import_module(module_name)
            print(f"[OK] {package_name}")
        except ImportError:
            print(f"[FAIL] {package_name} is missing")
            failed = True

    print("\nChecking project files:")

    for relative_path in REQUIRED_PATHS:
        file_path = BASE_DIR / relative_path

        if file_path.is_file():
            print(f"[OK] {relative_path}")
        else:
            print(f"[FAIL] {relative_path} not found")
            failed = True

    print("\nChecking Flask application:")

    try:
        sys.path.insert(0, str(BASE_DIR))

        from src.server.app import create_app

        app = create_app()

        if app:
            print("[OK] Flask application import")
        else:
            print("[FAIL] Flask application creation")
            failed = True

    except Exception as error:
        print(f"[FAIL] Flask application: {error}")
        failed = True

    print("\n" + "=" * 55)

    if failed:
        print("ENVIRONMENT CHECK: FAILED")
        return 1

    print("ENVIRONMENT CHECK: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(check_environment())
