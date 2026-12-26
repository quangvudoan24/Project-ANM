"""
Project ANM - Monitoring Service
Responsible: Thuy Vy
"""

import math
import time
from datetime import datetime
import pytest
from src.monitoring.collector import SystemCollector
from src.monitoring.metrics import create_metrics
from src.common.metrics_schema import validate_metrics

def test_cpu_usage():
    collector = SystemCollector()
    cpu = collector.get_cpu_usage()
    assert isinstance(cpu, float)
    assert math.isfinite(cpu)
    assert 0 <= cpu <= 100

def test_ram_usage():
    collector = SystemCollector()
    ram = collector.get_ram_usage()
    assert isinstance(ram, float)
    assert math.isfinite(ram)
    assert 0 <= ram <= 100

def test_network_usage():
    collector = SystemCollector()
    network_in, network_out = collector.get_network_usage()
    assert isinstance(network_in, float)
    assert isinstance(network_out, float)
    assert math.isfinite(network_in)
    assert math.isfinite(network_out)
    assert network_in >= 0
    assert network_out >= 0

def test_create_metrics():
    metrics = create_metrics(
        cpu_usage=45.5,
        ram_usage=60.2,
        network_in=1200.0,
        network_out=850.0,
        request_rate=0.0
    )

    expected_fields = {
        "timestamp",
        "cpu_usage",
        "ram_usage",
        "network_in",
        "network_out",
        "request_rate"
    }

    assert set(metrics.keys()) == expected_fields
    assert metrics["cpu_usage"] == 45.5
    assert metrics["ram_usage"] == 60.2
    assert metrics["network_in"] == 1200.0
    assert metrics["network_out"] == 850.0
    assert metrics["request_rate"] == 0.0
    assert isinstance(metrics["timestamp"], str)
    timestamp = datetime.fromisoformat(
        metrics["timestamp"].replace("Z", "+00:00")
    )
    assert timestamp.tzinfo is not None

@pytest.mark.parametrize("field,value", [
    ("cpu_usage", -1),
    ("cpu_usage", 101),
    ("ram_usage", -1),
    ("ram_usage", 101),
    ("network_in", -100),
    ("network_out", -100),
    ("request_rate", -1),
    ("cpu_usage", float("nan")),
    ("ram_usage", float("inf")),
    ("network_in", float("-inf")),
])
def test_invalid_metrics(field, value):

    data = {
        "cpu_usage": 45.0,
        "ram_usage": 60.0,
        "network_in": 100.0,
        "network_out": 100.0,
        "request_rate": 0.0
    }

    data[field] = value
    with pytest.raises(ValueError):
        create_metrics(**data)

def test_metrics_schema():
    metrics = create_metrics(
        cpu_usage=45.5,
        ram_usage=60.2,
        network_in=1200.0,
        network_out=850.0,
        request_rate=0.0
    )
    is_valid, error = validate_metrics(metrics)
    assert is_valid is True
    assert error is None

def test_collection_stability():
    collector = SystemCollector()
    records = []
    for _ in range(5):
        system_data = collector.collect_system_metrics()
        metrics = create_metrics(
            cpu_usage=system_data["cpu_usage"],
            ram_usage=system_data["ram_usage"],
            network_in=system_data["network_in"],
            network_out=system_data["network_out"],
            request_rate=0.0
        )
        is_valid, error = validate_metrics(metrics)
        assert is_valid, error
        records.append(metrics)
        time.sleep(1)

    assert len(records) == 5

    for record in records:
        assert 0 <= record["cpu_usage"] <= 100
        assert 0 <= record["ram_usage"] <= 100
        assert record["network_in"] >= 0
        assert record["network_out"] >= 0

def test_invalid_boolean_metrics():

    with pytest.raises(ValueError):
        create_metrics(
            cpu_usage=True,
            ram_usage=60,
            network_in=100,
            network_out=100,
            request_rate=0
        )
