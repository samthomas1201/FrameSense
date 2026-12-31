from datetime import timezone
from unittest.mock import patch

from agent.models.telemetry import MemoryStats, TelemetrySnapshot
from agent.sampler import collect_snapshot

def test_collect_snapshot_returns_correct_telemetry():
    with (
        patch("agent.sampler.get_cpu_usage", return_value=25.0) as mock_cpu, \
         patch("agent.sampler.get_per_core_usage", return_value=[10.0, 20.0, 30.0, 40.0]) as mock_per_core, 
         patch("agent.sampler.get_memory_usage", return_value=MemoryStats(total_bytes=16 * (1024 ** 3), available_bytes=8 * (1024 ** 3), usage_percent=50.0)) as mock_memory
    ):
        snapshot = collect_snapshot(interval=0.5)
        assert isinstance(snapshot, TelemetrySnapshot)
        assert snapshot.cpu.usage_percent == 25.0
        assert snapshot.cpu.per_core_percent == (10.0, 20.0, 30.0, 40.0)
        assert snapshot.memory.total_bytes == 16 * (1024 ** 3)
        assert snapshot.memory.available_bytes == 8 * (1024 ** 3)
        assert snapshot.memory.usage_percent == 50.0
        assert snapshot.timestamp.tzinfo == timezone.utc

        mock_cpu.assert_called_once_with(0.5)
        mock_per_core.assert_called_once_with(0.5)
        mock_memory.assert_called_once_with()
