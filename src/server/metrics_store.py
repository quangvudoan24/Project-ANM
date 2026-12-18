"""
Project ANM - Metrics Store
Responsible: Quang Vu

SQLite storage for metrics received by Flask Server.
"""

import json
import sqlite3
from contextlib import contextmanager

from config.settings import BASE_DIR


DATABASE_DIR = BASE_DIR / "data"
DATABASE_PATH = DATABASE_DIR / "metrics.db"


@contextmanager
def get_connection():
    """Create and safely close a SQLite connection."""

    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialize_store():
    """Create metrics table if it does not exist."""

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                payload TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_metrics_timestamp
            ON metrics(timestamp)
        """)


def save_metrics(data):
    """Save one validated metrics record."""

    payload = json.dumps(
        data,
        ensure_ascii=False,
        allow_nan=False
    )

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO metrics (timestamp, payload)
            VALUES (?, ?)
            """,
            (data["timestamp"], payload)
        )

        return cursor.lastrowid


def get_latest_metrics():
    """Return the most recently received metrics."""

    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT payload
            FROM metrics
            ORDER BY id DESC
            LIMIT 1
            """
        ).fetchone()

    if row is None:
        return None

    return json.loads(row["payload"])


def get_metrics(limit=100):
    """Return recent metrics, newest first."""

    limit = max(1, min(int(limit), 1000))

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT payload
            FROM metrics
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

    return [json.loads(row["payload"]) for row in rows]
