"""Project logger configuration for the core layer.

The module provides a consistent logging setup with colored console output,
a rotating file handler, and a small helper to obtain named loggers.
"""

from __future__ import annotations

import logging
import os
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Final

from src.core.constants import DEFAULT_LOG_DIRECTORY, DEFAULT_LOG_FILENAME

_DEFAULT_LOG_LEVEL: Final[str] = "INFO"


class ColoredFormatter(logging.Formatter):
    """Formatter that adds ANSI colors to console output."""

    _COLORS: Final[dict[int, str]] = {
        logging.DEBUG: "\033[36m",
        logging.INFO: "\033[32m",
        logging.WARNING: "\033[33m",
        logging.ERROR: "\033[31m",
        logging.CRITICAL: "\033[35m",
    }

    def format(self, record: logging.LogRecord) -> str:
        color = self._COLORS.get(record.levelno, "\033[0m")
        record.msg = f"{color}{record.msg}\033[0m"
        return super().format(record)


def configure_logging(
    log_level: str | None = None,
    log_dir: str | os.PathLike[str] | None = None,
) -> None:
    """Configure application-wide logging."""
    level_name = (log_level or os.getenv("LOG_LEVEL") or _DEFAULT_LOG_LEVEL).upper()
    level = getattr(logging, level_name, logging.INFO)

    log_directory = Path(log_dir or os.getenv("LOG_DIR") or DEFAULT_LOG_DIRECTORY)
    log_directory.mkdir(parents=True, exist_ok=True)

    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    root_logger.handlers.clear()

    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(level)
    stream_handler.setFormatter(ColoredFormatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
    root_logger.addHandler(stream_handler)

    file_handler = RotatingFileHandler(
        log_directory / DEFAULT_LOG_FILENAME,
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8",
    )
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)
    root_logger.addHandler(file_handler)


def get_logger(
    name: str,
    log_level: str | None = None,
    log_dir: str | os.PathLike[str] | None = None,
) -> logging.Logger:
    """Get a configured logger for the given name."""
    configure_logging(log_level=log_level, log_dir=log_dir)
    logger = logging.getLogger(name)
    logger.setLevel(logging.getLogger().level)
    logger.propagate = True
    return logger
