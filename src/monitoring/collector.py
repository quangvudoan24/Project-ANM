"""
Project ANM - System Metrics Collector
Responsible: Thuy Vy
"""

import time
import psutil

class SystemCollector:
    def __init__(self):
        """Initialize system and network counters."""
        self.previous_network = psutil.net_io_counters()
        self.previous_time = time.monotonic()

        # Request Rate counters
        self.previous_requests = None
        self.previous_request_time = None

    def get_cpu_usage(self):
        """Get CPU usage percentage."""
        return float(psutil.cpu_percent(interval=1))

    def get_ram_usage(self):
        """Get RAM usage percentage."""
        memory = psutil.virtual_memory()
        return float(memory.percent)

    def get_network_usage(self):
        """Calculate network traffic in bytes per second."""
        current_network = psutil.net_io_counters()
        current_time = time.monotonic()
        elapsed_time = current_time - self.previous_time
        if elapsed_time <= 0:
            self.previous_network = current_network
            self.previous_time = current_time
            return 0.0, 0.0
        
        network_in = (
            current_network.bytes_recv -
            self.previous_network.bytes_recv
        ) / elapsed_time
        network_out = (
            current_network.bytes_sent -
            self.previous_network.bytes_sent
        ) / elapsed_time
        self.previous_network = current_network
        self.previous_time = current_time
        
        return (
            max(0.0, float(network_in)),
            max(0.0, float(network_out))
        )

    def get_request_rate(self, total_requests):
        """Calculate HTTP request rate (requests/second)."""
        if (
            isinstance(total_requests, bool)
            or not isinstance(total_requests, int)
            or total_requests < 0
        ):
            raise ValueError(
                "total_requests must be a non-negative integer"
            )

        current_time = time.monotonic()

        if self.previous_requests is None:
            self.previous_requests = total_requests
            self.previous_request_time = current_time
            return 0.0
        elapsed_time = (
            current_time - self.previous_request_time
        )

        # Handle request counter reset after Server restart
        if total_requests < self.previous_requests:
            self.previous_requests = total_requests
            self.previous_request_time = current_time
            return 0.0

        if elapsed_time <= 0:
            return 0.0
        request_difference = (
            total_requests - self.previous_requests
        )
        request_rate = request_difference / elapsed_time
        self.previous_requests = total_requests
        self.previous_request_time = current_time
        return float(request_rate)

    def collect_system_metrics(self):
        """Collect CPU, RAM and network metrics."""
        cpu_usage = self.get_cpu_usage()
        ram_usage = self.get_ram_usage()
        network_in, network_out = self.get_network_usage()

        return {
            "cpu_usage": cpu_usage,
            "ram_usage": ram_usage,
            "network_in": network_in,
            "network_out": network_out
        }
