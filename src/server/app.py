
"""
Project ANM - Flask Application
Responsible: Quang Vu
"""
from src.server.alert_store import initialize_alert_store
from flask import Flask, jsonify, Response, request
from prometheus_client import (
    CollectorRegistry,
    Gauge,
    generate_latest,
    CONTENT_TYPE_LATEST,
)

from config.settings import (
    APP_NAME,
    APP_VERSION,
    DEBUG,
    MAX_CONTENT_LENGTH,
)

from src.server.routes import api_bp
from src.server.metrics_store import (
    get_latest_metrics,
    initialize_store,
)


def create_app():
    """Create and configure the Flask application."""

    app = Flask(__name__)
        # HTTP request counter
    app.config["TOTAL_REQUESTS"] = 0

    EXCLUDED_PATHS = {
        "/api/request-count",
        "/metrics",
        "/health",
        "/api/health",
    }

    @app.before_request
    def count_requests():
        """Count incoming HTTP requests, excluding internal endpoints."""

        if request.path not in EXCLUDED_PATHS:
            app.config["TOTAL_REQUESTS"] += 1
    
    # Initialize SQLite metrics storage
    initialize_store()
    initialize_alert_store()

    app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH
    app.config["JSON_SORT_KEYS"] = False

    # Register REST API Blueprint
    app.register_blueprint(api_bp)

    # Prometheus metrics registry
    registry = CollectorRegistry()

    metrics_available = Gauge(
        "anm_metrics_available",
        "Whether valid metrics data is available",
        registry=registry,
    )

    cpu_usage = Gauge(
        "anm_cpu_usage_percent",
        "CPU usage percentage",
        registry=registry,
    )

    ram_usage = Gauge(
        "anm_ram_usage_percent",
        "RAM usage percentage",
        registry=registry,
    )

    network_in = Gauge(
        "anm_network_in_bytes_per_second",
        "Network incoming traffic in bytes per second",
        registry=registry,
    )

    network_out = Gauge(
        "anm_network_out_bytes_per_second",
        "Network outgoing traffic in bytes per second",
        registry=registry,
    )

    request_rate = Gauge(
        "anm_request_rate_per_second",
        "HTTP request rate per second",
        registry=registry,
    )

    @app.route("/metrics", methods=["GET"])
    def prometheus_metrics():
        """Expose latest stored metrics for Prometheus."""

        data = get_latest_metrics()

        if data is None:
            metrics_available.set(0)
        else:
            metrics_available.set(1)
            cpu_usage.set(data["cpu_usage"])
            ram_usage.set(data["ram_usage"])
            network_in.set(data["network_in"])
            network_out.set(data["network_out"])
            request_rate.set(data["request_rate"])

        return Response(
            generate_latest(registry),
            mimetype=CONTENT_TYPE_LATEST,
        )

    # Server health check
    @app.route("/health", methods=["GET"])
    def health_check():
        return jsonify({
            "status": "healthy",
            "application": APP_NAME,
            "version": APP_VERSION,
        }), 200

    # Request count API for Monitoring module
    @app.route("/api/request-count", methods=["GET"])
    def get_request_count():
        return jsonify({
            "total_requests": app.config["TOTAL_REQUESTS"]
        }), 200
    return app


if __name__ == "__main__":
    application = create_app()

    application.run(
        host="0.0.0.0",
        port=5000,
        debug=DEBUG,
    )
