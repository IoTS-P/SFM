"""Abstract base class for parsers."""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from src.models.document import Document


class BaseParser(ABC):
    """Interface for document parsers."""

    @abstractmethod
    def supports(self, path: Path) -> bool:
        """Return True when this parser can read the given file."""

    @abstractmethod
    def parse(self, path: Path) -> Document:
        """Parse a file into a Document model."""
