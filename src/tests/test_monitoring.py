import math
import pytest
from src.monitoring.collector import SystemCollector
from src.monitoring.metrics import create_metrics

def test_cpu_usage():
    collector = SystemCollector()
    cpu = collector.get_cpu_usage()

    assert isinstance(cpu, float)
    assert 0 <= cpu <= 100

def test_ram_usage():
    collector = SystemCollector()
    ram = collector.get_ram_usage()

    assert isinstance(ram, float)
    assert 0 <= ram <= 100

def test_network_usage():
    collector = SystemCollector()
    network_in, network_out = collector.get_network_usage()
    assert isinstance(network_in, float)
    assert isinstance(network_out, float)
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

def test_invalid_metrics():
    with pytest.raises(ValueError):
        create_metrics(
            cpu_usage=-1,
            ram_usage=60,
            network_in=100,
            network_out=100,
            request_rate=0
        )

    with pytest.raises(ValueError):
        create_metrics(
            cpu_usage=101,
            ram_usage=60,
            network_in=100,
            network_out=100,
            request_rate=0
        )
