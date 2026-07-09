"""
File management utilities.
"""

from pathlib import Path


def create_folder(path: str) -> Path:
    """
    Create folder if it does not exist.
    """
    folder = Path(path)
    folder.mkdir(parents=True, exist_ok=True)
    return folder