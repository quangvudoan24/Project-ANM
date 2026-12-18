
"""
Project ANM - Shared Constants
Responsible: Quang Vu
"""

# Application
APP_NAME = "Project ANM"
APP_VERSION = "1.0.0"

# System status
STATUS_RUNNING = "running"
STATUS_HEALTHY = "healthy"
STATUS_DEGRADED = "degraded"
STATUS_OFFLINE = "offline"

# Alert severity
SEVERITY_INFO = "INFO"
SEVERITY_WARNING = "WARNING"
SEVERITY_CRITICAL = "CRITICAL"

VALID_ALERT_SEVERITIES = (
    SEVERITY_INFO,
    SEVERITY_WARNING,
    SEVERITY_CRITICAL,
)

# Metric field names
METRIC_TIMESTAMP = "timestamp"
METRIC_CPU_USAGE = "cpu_usage"
METRIC_RAM_USAGE = "ram_usage"
METRIC_NETWORK_IN = "network_in"
METRIC_NETWORK_OUT = "network_out"
METRIC_REQUEST_RATE = "request_rate"

METRIC_FIELDS = (
    METRIC_TIMESTAMP,
    METRIC_CPU_USAGE,
    METRIC_RAM_USAGE,
    METRIC_NETWORK_IN,
    METRIC_NETWORK_OUT,
    METRIC_REQUEST_RATE,
)

# Alert field names
ALERT_ID = "alert_id"
ALERT_TIMESTAMP = "timestamp"
ALERT_SEVERITY = "severity"
ALERT_TYPE = "type"
ALERT_MESSAGE = "message"
ALERT_SOURCE = "source"
