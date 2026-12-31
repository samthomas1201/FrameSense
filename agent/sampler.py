from datetime import datetime, timezone

from agent.collectors.system import (
    get_cpu_usage,
    get_per_core_usage,
    get_memory_usage   
)

from agent.models.telemetry import TelemetrySnapshot, CPUStats

def collect_snapshot(interval: float = 1.0) -> TelemetrySnapshot:
    cpu = CPUStats(
        usage_percent=get_cpu_usage(interval),
        per_core_percent=tuple(get_per_core_usage(interval))
    )
    memory = get_memory_usage()
    """sequence of steps to collect a telemetry snapshot."""
    timestamp = datetime.now(timezone.utc)
    return TelemetrySnapshot(
       timestamp = timestamp,
        cpu=cpu,
        memory=memory
    )