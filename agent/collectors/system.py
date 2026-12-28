import math

import psutil


def get_cpu_usage(interval: float = 1.0) -> float:
    """
    Get the current CPU usage percentage.

    Args:
        interval (float): duration in seconds over which CPU utilization is measured.

    Returns:
        float: The CPU usage percentage.
    
    Raises: 
        TypeError: If the interval is not a number.
        ValueError: If the interval is not a positive, finite number.
    """
    if not isinstance(interval, (int, float)) or isinstance(interval, bool):
        raise TypeError("Interval must be an integer or float, excluding boolean values."
        "")
    
    if interval <= 0 or not math.isfinite(interval):
        raise ValueError("Interval must be a positive, finite number.")
    
    return psutil.cpu_percent(interval=interval)
    
