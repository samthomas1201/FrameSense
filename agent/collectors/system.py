import math

import psutil

from agent.models.telemetry import MemoryStats

def _validate_interval(interval: float) -> None:
        """
        
        Validate the interval for CPU usage functions.

        Args:
            interval (float): The interval to validate.

        Raises:
            TypeError: If the interval is not a number.
            ValueError: If the interval is not a positive, finite number.
        """
        if not isinstance(interval, (int, float)) or isinstance(interval, bool):
            raise TypeError(
                 "Interval must be an integer or float, excluding boolean values."
            )
        
        if interval <= 0 or not math.isfinite(interval):
            raise ValueError("Interval must be a positive, finite number.")


def get_cpu_usage(interval: float = 1.0) -> float:
    """
    Get the current CPU usage percentage.

    """

    _validate_interval(interval)
    
    return psutil.cpu_percent(interval=interval)

def get_per_core_usage(interval: float = 1.0) -> list[float]:
    """
    Get the CPU usage percentage for logical processor.
    Args:
        interval (float): duration in seconds over which CPU utilization is measured.

    Returns:
        list[float]: The CPU usage percentage for each core.

    Raises:
        TypeError: If the interval is not a number.
        ValueError: If the interval is not a positive, finite number.
    """
    _validate_interval(interval)

    return psutil.cpu_percent(interval=interval, percpu=True)

def get_memory_usage() -> MemoryStats:
     """ 
     Get current memory statistics.

     Returns:
         MemoryStats: A snapshot of the current memory utilization.
     """

     mem = psutil.virtual_memory()

     return MemoryStats(
         total_bytes=mem.total,
         available_bytes=mem.available,
         usage_percent=mem.percent
     )

        
    
