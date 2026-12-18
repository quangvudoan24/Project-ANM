
import os
from pathlib import Path
from dotenv import load_dotenv

# Xác định thư mục gốc của project
BASE_DIR = Path(__file__).resolve().parent.parent

# Đọc cấu hình từ file .env nếu có
load_dotenv(BASE_DIR / ".env")

# Flask Server
SERVER_HOST = os.getenv("SERVER_HOST", "0.0.0.0")
SERVER_PORT = int(os.getenv("SERVER_PORT", "5000"))
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# Application
APP_NAME = "Project ANM"
APP_VERSION = "1.0.0"

# API
API_PREFIX = "/api"

# Prometheus
PROMETHEUS_ENABLED = True
PROMETHEUS_METRICS_PATH = "/metrics"

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Security
MAX_CONTENT_LENGTH = 1024 * 1024

# Environment
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
