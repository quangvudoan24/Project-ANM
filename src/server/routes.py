
"""
Project ANM - Server REST API Routes
Responsible: Quang Vu
"""

import sqlite3

from src.common.alert_schema import validate_alert
from src.server.alert_store import (
    save_alert,
    get_alert,
    get_latest_alert,
    get_alerts,
)

from flask import Blueprint, jsonify, request

from src.common.metrics_schema import validate_metrics
from src.detection.detector import detect_dos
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
    """Receive, store metrics and process detection alerts."""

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
        # 1. Store validated metrics
        record_id = save_metrics(data)

        # 2. Analyze metrics using Detection module
        detection_result = detect_dos(data)

        # 3. Store generated alerts
        saved_alerts = []

        for alert in detection_result["alerts"]:
            try:
                alert_record_id = save_alert(alert)
                saved_alerts.append({
                    "alert_id": alert["alert_id"],
                    "record_id": alert_record_id,
                    "type": alert["type"],
                    "severity": alert["severity"],
                })
            except sqlite3.IntegrityError:
                # Ignore an alert whose ID already exists.
                continue

        return jsonify({
            "status": "success",
            "message": "Metrics received and analyzed successfully",
            "record_id": record_id,
            "detection": {
                "is_dos_suspected": detection_result["is_dos_suspected"],
                "alerts_generated": len(detection_result["alerts"]),
                "alerts_saved": len(saved_alerts),
                "alerts": saved_alerts,
            },
        }), 201

    except (ValueError, TypeError):
        return jsonify({
            "error": "Invalid metrics data"
        }), 400

    except Exception:
        return jsonify({
            "error": "Failed to process metrics"
        }), 500

@api_bp.route("/metrics/latest", methods=["GET"])
def latest_metrics():
    """Retrieve the latest metrics record."""

    try:
        data = get_latest_metrics()

        if data is None:
            return jsonify({
                "success": False,
                "error": "No metrics found."
            }), 404

        return jsonify({
            "success": True,
            "data": data
        }), 200

    except Exception:
        return jsonify({
            "success": False,
            "error": "Failed to retrieve latest metrics."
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

@api_bp.route("/alerts", methods=["POST"])
def receive_alert():
    """Receive and store a security alert."""

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "error": "Request body must be a JSON object."
        }), 400

    is_valid, error = validate_alert(data)

    if not is_valid:
        return jsonify({
            "success": False,
            "error": error
        }), 400

    try:
        record_id = save_alert(data)

        return jsonify({
            "success": True,
            "message": "Alert received successfully.",
            "record_id": record_id
        }), 201

    except sqlite3.IntegrityError:
        return jsonify({
            "success": False,
            "error": "Alert ID already exists."
        }), 409


@api_bp.route("/alerts", methods=["GET"])
def list_alerts():
    """Retrieve alert history."""

    try:
        limit = int(request.args.get("limit", 100))

        if not 1 <= limit <= 1000:
            raise ValueError

    except ValueError:
        return jsonify({
            "success": False,
            "error": "Limit must be between 1 and 1000."
        }), 400

    alerts = get_alerts(limit)

    return jsonify({
        "success": True,
        "count": len(alerts),
        "data": alerts
    }), 200


@api_bp.route("/alerts/latest", methods=["GET"])
def latest_alert():
    """Retrieve the latest alert."""

    alert = get_latest_alert()

    if alert is None:
        return jsonify({
            "success": False,
            "error": "No alerts found."
        }), 404

    return jsonify({
        "success": True,
        "data": alert
    }), 200


@api_bp.route("/alerts/<string:alert_id>", methods=["GET"])
def alert_detail(alert_id):
    """Retrieve an alert by ID."""

    alert = get_alert(alert_id)

    if alert is None:
        return jsonify({
            "success": False,
            "error": "Alert not found."
        }), 404

    return jsonify({
        "success": True,
        "data": alert
    }), 200