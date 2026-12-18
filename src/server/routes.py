
"""
Project ANM - Server REST API Routes
Responsible: Quang Vu
"""

from flask import Blueprint, jsonify, request

from src.common.metrics_schema import validate_metrics
from src.server.metrics_store import (
    save_metrics,
    get_latest_metrics,
    get_metrics,
)

api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.route("/health", methods=["GET"])
def health_check():
    """Check API server availability."""
    return jsonify({
        "status": "healthy",
        "service": "Project ANM API",
    }), 200


@api_bp.route("/system/status", methods=["GET"])
def system_status():
    """Return basic server application status."""
    return jsonify({
        "application": "Project ANM",
        "status": "running",
        "api_version": "1.0.0",
    }), 200


@api_bp.route("/metrics", methods=["POST"])
def receive_metrics():
    """Receive and store metrics from Monitoring."""

    if not request.is_json:
        return jsonify({
            "error": "Content-Type must be application/json"
        }), 415

    data = request.get_json(silent=True)

    if data is None:
        return jsonify({
            "error": "Invalid or empty JSON body"
        }), 400

    is_valid, error_message = validate_metrics(data)

    if not is_valid:
        return jsonify({
            "error": "Invalid metrics data",
            "details": error_message,
        }), 400

    try:
        record_id = save_metrics(data)

        return jsonify({
            "status": "success",
            "message": "Metrics received successfully",
            "record_id": record_id,
        }), 201

    except (ValueError, TypeError):
        return jsonify({
            "error": "Invalid metrics data"
        }), 400

    except Exception:
        return jsonify({
            "error": "Failed to store metrics"
        }), 500


@api_bp.route("/metrics/latest", methods=["GET"])
def latest_metrics():
    """Return the latest received metrics."""

    try:
        data = get_latest_metrics()

        if data is None:
            return jsonify({
                "message": "No metrics available"
            }), 404

        return jsonify({
            "status": "success",
            "data": data,
        }), 200

    except Exception:
        return jsonify({
            "error": "Failed to retrieve metrics"
        }), 500



@api_bp.route("/metrics", methods=["GET"])
def metrics_history():
    """Return recent metrics."""

    raw_limit = request.args.get("limit")

    if raw_limit is None:
        limit = 100
    else:
        try:
            limit = int(raw_limit)
        except (ValueError, TypeError):
            return jsonify({
                "error": "limit must be a positive integer"
            }), 400

    if limit < 1:
        return jsonify({
            "error": "limit must be a positive integer"
        }), 400

    if limit > 1000:
        return jsonify({
            "error": "limit must not exceed 1000"
        }), 400

    try:
        data = get_metrics(limit)

        return jsonify({
            "status": "success",
            "count": len(data),
            "data": data,
        }), 200

    except Exception:
        return jsonify({
            "error": "Failed to retrieve metrics"
        }), 500
