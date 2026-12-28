from dataclasses import dataclass

@dataclass(frozen=True)
class MemoryStats:
    """this class represents memory statistics."""
    total_bytes: int
    available_bytes: int
    usage_percent: float
