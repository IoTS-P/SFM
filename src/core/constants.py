"""Centralized constants for the Semantic File Manager core layer."""

from __future__ import annotations

from typing import Final

DEFAULT_CONFIG_FILENAME: Final[str] = "settings.yaml"
DEFAULT_ENV_FILENAME: Final[str] = ".env"
DEFAULT_LOG_DIRECTORY: Final[str] = "logs"
DEFAULT_LOG_FILENAME: Final[str] = "semantic-file-manager.log"
SUPPORTED_FILE_TYPES: Final[tuple[str, ...]] = (
    "pdf",
    "docx",
    "pptx",
    "xlsx",
    "txt",
    "md",
    "markdown",
    "png",
    "jpg",
    "jpeg",
)
