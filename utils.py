"""
utils.py

Common utility functions for the MongoDB to PostgreSQL migration tool.
"""

from __future__ import annotations

import logging
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import List


# ==========================================================
# Logger
# ==========================================================

def setup_logger() -> logging.Logger:
    """Configure and return the application logger."""

    logger = logging.getLogger("mongodb_to_postgresql")

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "[%(asctime)s] %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    return logger


logger = setup_logger()


# ==========================================================
# Directory Utilities
# ==========================================================

def create_directory(path: str | Path) -> Path:
    """Create a directory if it does not exist."""

    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)

    return path


# ==========================================================
# File Utilities
# ==========================================================

def get_json_files(folder: str | Path) -> List[Path]:
    """Return all JSON files from a folder."""

    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")

    return sorted(folder.glob("*.json"))


def ensure_file_exists(file_path: str | Path) -> Path:
    """Ensure the given file exists."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(file_path)

    return file_path


# ==========================================================
# Command Execution
# ==========================================================

def run_command(command: list[str]) -> None:
    """Execute a shell command."""

    logger.info("Running: %s", " ".join(command))

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        logger.error(result.stderr.strip())
        raise RuntimeError(result.stderr.strip())

    if result.stdout.strip():
        logger.info(result.stdout.strip())


def get_sql_files(folder):
    """
    Return all SQL files from a folder.
    """

    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")

    return sorted(folder.glob("*.sql"))

# ==========================================================
# Timestamp
# ==========================================================

def current_timestamp() -> str:
    """Return current timestamp."""

    return datetime.now().strftime("%Y%m%d_%H%M%S")