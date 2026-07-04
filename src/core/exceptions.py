"""Exception hierarchy for the Semantic File Manager core layer."""

from __future__ import annotations


class SemanticFileManagerError(Exception):
    """Base exception for all project-specific errors."""


class ParserError(SemanticFileManagerError):
    """Raised when a parser cannot process a file."""


class ProviderError(SemanticFileManagerError):
    """Raised when a provider cannot fulfill an operation."""


class PipelineError(SemanticFileManagerError):
    """Raised when a pipeline operation fails."""


class ConfigError(SemanticFileManagerError):
    """Raised when configuration cannot be loaded or validated."""


class ValidationError(SemanticFileManagerError):
    """Raised when incoming data violates expected constraints."""


class StorageError(SemanticFileManagerError):
    """Raised when storage operations fail."""


class RegistryError(SemanticFileManagerError):
    """Raised when registry operations fail."""
