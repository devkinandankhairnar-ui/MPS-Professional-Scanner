"""
Validation utilities.
"""

from pathlib import Path


def folder_exists(path: str) -> bool:
    """
    Check whether folder exists.
    """
    return Path(path).exists()


def file_exists(path: str) -> bool:
    """
    Check whether file exists.
    """
    return Path(path).is_file()