"""Abstract base class for LLM providers."""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.models.document import Document


class BaseProvider(ABC):
    """Interface for all document processing providers."""

    @abstractmethod
    def initialize(self) -> None:
        """Initialize provider-specific resources."""

    @abstractmethod
    def process(self, document: Document) -> str:
        """Process a document and return a structured response."""
