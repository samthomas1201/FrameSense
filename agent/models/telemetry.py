from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class MemoryStats:
    """this class represents a snapshot of physical memory utilization."""
    total_bytes: int
    available_bytes: int
    usage_percent: float

@dataclass(frozen=True)
class CPUStats:
    """this class represents a snapshot of CPU utilization."""
    usage_percent: float
    per_core_percent: tuple[float, ...]

@dataclass(frozen=True)
class TelemetrySnapshot:
    """Represent a timestamped snapshot of system telemetry."""
    timestamp: datetime
    cpu: CPUStats
    memory: MemoryStats