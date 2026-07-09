"""
General helper functions.
"""

from datetime import datetime


def current_timestamp() -> str:
    """
    Returns current timestamp.
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def banner(title: str) -> str:
    """
    Returns formatted banner text.
    """
    line = "=" * 60
    return f"\n{line}\n{title}\n{line}"