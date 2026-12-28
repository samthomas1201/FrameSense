import pytest

from unittest.mock import patch, Mock

from agent.collectors.system import get_cpu_usage, get_per_core_usage
from agent.models.telemetry import MemoryStats



@pytest.mark.parametrize("collector", [get_cpu_usage, get_per_core_usage])
@pytest.mark.parametrize("invalid_interval", [-1.0, 0.0, -0.5, float('inf'), float('-inf'), float('nan')])
def test_invalid_interval_value(collector, invalid_interval):
    with pytest.raises(ValueError):
        collector(interval=invalid_interval)




@pytest.mark.parametrize("collector", [get_cpu_usage, get_per_core_usage])
@pytest.mark.parametrize("invalid_interval", ["string", None, True, False, [], {}])
def test_invalid_interval_type(collector, invalid_interval):
    with pytest.raises(TypeError):
        collector(interval=invalid_interval)


@pytest.mark.parametrize("cpu_usage", [0.0, 0.1, 42.5, 99.9, 100.0])
def test_cpu_usage_returns_correct_value(cpu_usage):
    with patch("agent.collectors.system.psutil.cpu_percent", return_value = cpu_usage) as mock_cpu_percent:
        result = get_cpu_usage()
        mock_cpu_percent.assert_called_once_with(interval=1.0)
        assert result==cpu_usage

@pytest.mark.parametrize("interval", [0.1, 0.5, 1.0, 2, 5.0, 10.0])
def test_custom_sampling_interval(interval):
    with patch("agent.collectors.system.psutil.cpu_percent", return_value =42.5) as mock_cpu_interval:
        result = get_cpu_usage(interval=interval)
        mock_cpu_interval.assert_called_once_with(interval=interval)
        assert result==42.5

def test_cpu_usage_dependency_failure():
    with patch("agent.collectors.system.psutil.cpu_percent", side_effect=OSError("Operating System Failure")) as mock_dependency:
        with pytest.raises(OSError):
            get_cpu_usage()
        mock_dependency.assert_called_once_with(interval=1.0)

@pytest.mark.parametrize("cpu_count", [4, 8, 24, 64])
def test_per_core_usage_with_various_cpu_counts(cpu_count):
    expected_usage = [float(i) for i in range(cpu_count)]
    with patch("agent.collectors.system.psutil.cpu_percent", return_value=expected_usage) as mock_cpu_percent:
        result = get_per_core_usage()
        mock_cpu_percent.assert_called_once_with(interval=1.0, percpu=True)
        assert result == expected_usage

@pytest.mark.parametrize("total, available, percent", [
                                                (8 * (1024 ** 3), 8 * (1024 ** 3), 0.0),
                                                (16 * (1024 ** 3), 8 * (1024 ** 3), 50.0),
                                                (32 * (1024 ** 3), 8 * (1024 ** 3), 75.0),
                                                (64 * (1024 ** 3), 4 * (1024 ** 3), 93.75),
                                                (128 * (1024 ** 3), 0* (1024 ** 3), 100.0)
                                                ])
def test_memory_usage_returns_correct_stats(total, available, percent):
    from agent.collectors.system import get_memory_usage
    mock_memory_stats = Mock()
    mock_memory_stats.total = total
    mock_memory_stats.available = available
    mock_memory_stats.percent = percent
    with patch("agent.collectors.system.psutil.virtual_memory", return_value=mock_memory_stats) as mock_virtual_memory:
        result = get_memory_usage()
        mock_virtual_memory.assert_called_once_with()
        expected = MemoryStats(
            total_bytes=mock_memory_stats.total,
            available_bytes=mock_memory_stats.available,
            usage_percent=mock_memory_stats.percent
        )
        assert result == expected


def test_memory_usage_dependency_failure():
    from agent.collectors.system import get_memory_usage
    with patch("agent.collectors.system.psutil.virtual_memory", side_effect=OSError("Operating System Failure")) as mock_virtual_memory:
        with pytest.raises(OSError):
            get_memory_usage()
        mock_virtual_memory.assert_called_once_with()