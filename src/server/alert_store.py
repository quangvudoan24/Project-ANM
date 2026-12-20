
"""
Project ANM - Alert Store
Responsible: Quang Vu

SQLite storage for security alerts received by Flask Server.
"""

import json
import sqlite3

from src.server.metrics_store import get_connection


def initialize_alert_store():
    """Create alerts table and indexes if they do not exist."""

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                alert_id TEXT NOT NULL UNIQUE,
                timestamp TEXT NOT NULL,
                severity TEXT NOT NULL,
                type TEXT NOT NULL,
                message TEXT NOT NULL,
                source TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'RECEIVED',
                payload TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_alerts_timestamp
            ON alerts(timestamp)
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_alerts_severity
            ON alerts(severity)
        """)


def save_alert(data):
    """Save one validated alert record."""

    payload = json.dumps(
        data,
        ensure_ascii=False,
        allow_nan=False
    )

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO alerts (
                alert_id,
                timestamp,
                severity,
                type,
                message,
                source,
                payload
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["alert_id"],
                data["timestamp"],
                data["severity"],
                data["type"],
                data["message"],
                data["source"],
                payload,
            )
        )

        return cursor.lastrowid


def get_alert(alert_id):
    """Retrieve one alert by its alert ID."""

    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT id, alert_id, timestamp, severity,
                   type, message, source, status, payload
            FROM alerts
            WHERE alert_id = ?
            """,
            (alert_id,)
        ).fetchone()

    if row is None:
        return None

    result = json.loads(row["payload"])
    result["record_id"] = row["id"]
    result["status"] = row["status"]

    return result


def get_latest_alert():
    """Retrieve the most recently received alert."""

    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT alert_id
            FROM alerts
            ORDER BY id DESC
            LIMIT 1
            """
        ).fetchone()

    if row is None:
        return None

    return get_alert(row["alert_id"])


def get_alerts(limit=100):
    """Retrieve recent alerts, newest first."""

    limit = max(1, min(int(limit), 1000))

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT id, alert_id, timestamp, severity,
                   type, message, source, status, payload
            FROM alerts
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

    results = []

    for row in rows:
        alert = json.loads(row["payload"])
        alert["record_id"] = row["id"]
        alert["status"] = row["status"]
        results.append(alert)

    return results
