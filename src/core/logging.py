"""Logging configuration helpers."""

from __future__ import annotations

import logging
import os
from pathlib import Path
from typing import Final

DEFAULT_LOG_LEVEL: Final[str] = "INFO"


def configure_logging(log_level: str | None = None) -> None:
    """Configure application-wide logging."""
    level_name = (log_level or os.getenv("LOG_LEVEL") or DEFAULT_LOG_LEVEL).upper()
    level = getattr(logging, level_name, logging.INFO)

    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
