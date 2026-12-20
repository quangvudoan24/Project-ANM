"""
Project ANM - Server API Tests
Responsible: Quang Vu
"""

import pytest

import src.server.app as server_app
import src.server.metrics_store as metrics_store


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Create a Flask test client with an isolated SQLite database."""

    database_dir = tmp_path / "data"
    database_path = database_dir / "test_metrics.db"

    monkeypatch.setattr(metrics_store, "DATABASE_DIR", database_dir)
    monkeypatch.setattr(metrics_store, "DATABASE_PATH", database_path)

    monkeypatch.setattr(
        server_app,
        "initialize_store",
        metrics_store.initialize_store,
    )

    monkeypatch.setattr(
        server_app,
        "get_latest_metrics",
        metrics_store.get_latest_metrics,
    )

    app = server_app.create_app()
    app.config["TESTING"] = True

    return app.test_client()


@pytest.fixture
def valid_metrics():
    """Return a valid metrics payload."""

    return {
        "timestamp": "2026-12-18T04:45:53+00:00",
        "cpu_usage": 45.5,
        "ram_usage": 60.2,
        "network_in": 1200,
        "network_out": 850,
        "request_rate": 150,
    }

@pytest.fixture
def valid_alert():
    """Return a valid security alert payload."""

    return {
        "alert_id": "TEST-ALERT-001",
        "timestamp": "2026-12-19T14:23:41+00:00",
        "severity": "WARNING",
        "type": "HIGH_CPU",
        "message": "CPU usage exceeded warning threshold",
        "source": "TEST-CLIENT-01",
    }


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_api_health_endpoint(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_system_status_endpoint(client):
    response = client.get("/api/system/status")

    assert response.status_code == 200
    assert response.json["status"] == "running"


def test_receive_valid_metrics(client, valid_metrics):
    response = client.post("/api/metrics", json=valid_metrics)

    assert response.status_code == 201
    assert response.json["status"] == "success"
    assert response.json["record_id"] == 1


def test_receive_metrics_without_json_content_type(client, valid_metrics):
    response = client.post(
        "/api/metrics",
        data=str(valid_metrics),
        content_type="text/plain",
    )

    assert response.status_code == 415


def test_receive_invalid_metrics(client):
    response = client.post(
        "/api/metrics",
        json={"cpu_usage": 50},
    )

    assert response.status_code == 400
    assert response.json["error"] == "Invalid metrics data"


def test_receive_metrics_with_cpu_over_100(client, valid_metrics):
    valid_metrics["cpu_usage"] = 150

    response = client.post("/api/metrics", json=valid_metrics)

    assert response.status_code == 400


def test_latest_metrics_endpoint(client, valid_metrics):
    client.post("/api/metrics", json=valid_metrics)

    response = client.get("/api/metrics/latest")

    assert response.status_code == 200
    assert response.json["data"]["cpu_usage"] == 45.5


def test_latest_metrics_when_empty(client):
    response = client.get("/api/metrics/latest")

    assert response.status_code == 404


def test_metrics_history_endpoint(client, valid_metrics):
    client.post("/api/metrics", json=valid_metrics)

    response = client.get("/api/metrics?limit=10")

    assert response.status_code == 200
    assert response.json["count"] == 1
    assert len(response.json["data"]) == 1


@pytest.mark.parametrize(
    "limit",
    ["abc", "0", "-1", "1001"],
)
def test_metrics_history_invalid_limit(client, limit):
    response = client.get(f"/api/metrics?limit={limit}")

    assert response.status_code == 400


def test_prometheus_metrics_endpoint(client, valid_metrics):
    client.post("/api/metrics", json=valid_metrics)

    response = client.get("/metrics")

    assert response.status_code == 200
    assert b"anm_cpu_usage_percent 45.5" in response.data
    assert b"anm_ram_usage_percent 60.2" in response.data


def test_receive_valid_alert(client, valid_alert):
    response = client.post("/api/alerts", json=valid_alert)

    assert response.status_code == 201
    assert response.json["success"] is True
    assert response.json["record_id"] == 1


def test_receive_invalid_alert(client):
    response = client.post(
        "/api/alerts",
        json={"alert_id": "INVALID-001"},
    )

    assert response.status_code == 400
    assert response.json["success"] is False


def test_receive_alert_without_json(client):
    response = client.post(
        "/api/alerts",
        data="invalid data",
        content_type="text/plain",
    )

    assert response.status_code == 400


def test_receive_duplicate_alert(client, valid_alert):
    first_response = client.post(
        "/api/alerts",
        json=valid_alert,
    )

    second_response = client.post(
        "/api/alerts",
        json=valid_alert,
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409
    assert second_response.json["success"] is False


def test_alert_history_endpoint(client, valid_alert):
    client.post("/api/alerts", json=valid_alert)

    response = client.get("/api/alerts?limit=10")

    assert response.status_code == 200
    assert response.json["success"] is True
    assert response.json["count"] == 1
    assert response.json["data"][0]["alert_id"] == "TEST-ALERT-001"


def test_latest_alert_endpoint(client, valid_alert):
    client.post("/api/alerts", json=valid_alert)

    response = client.get("/api/alerts/latest")

    assert response.status_code == 200
    assert response.json["success"] is True
    assert response.json["data"]["alert_id"] == "TEST-ALERT-001"


def test_latest_alert_when_empty(client):
    response = client.get("/api/alerts/latest")

    assert response.status_code == 404


def test_alert_detail_endpoint(client, valid_alert):
    client.post("/api/alerts", json=valid_alert)

    response = client.get("/api/alerts/TEST-ALERT-001")

    assert response.status_code == 200
    assert response.json["success"] is True
    assert response.json["data"]["alert_id"] == "TEST-ALERT-001"


def test_alert_detail_not_found(client):
    response = client.get("/api/alerts/UNKNOWN-ALERT")

    assert response.status_code == 404


@pytest.mark.parametrize(
    "limit",
    ["abc", "0", "-1", "1001"],
)
def test_alert_history_invalid_limit(client, limit):
    response = client.get(f"/api/alerts?limit={limit}")

    assert response.status_code == 400
