"""Generic registry implementation for the core layer."""

from __future__ import annotations

from typing import TypeVar

from src.core.exceptions import RegistryError

T = TypeVar("T")


class Registry[T]:
    """A lightweight registry for managing named values.

    The registry is intentionally generic so it can later support parsers,
    providers, and plugins without requiring additional infrastructure.
    """

    def __init__(self) -> None:
        self._items: dict[str, T] = {}

    def register(self, name: str, value: T) -> None:
        """Register a new named item."""
        if self.exists(name):
            raise RegistryError(f"Registry entry already exists: {name}")
        self._items[name] = value

    def unregister(self, name: str) -> None:
        """Remove a named item from the registry."""
        if not self.exists(name):
            raise RegistryError(f"Registry entry does not exist: {name}")
        del self._items[name]

    def get(self, name: str) -> T:
        """Return a registered item by name."""
        if not self.exists(name):
            raise RegistryError(f"Registry entry does not exist: {name}")
        return self._items[name]

    def list(self) -> list[str]:
        """Return the registered names sorted in a deterministic order."""
        return sorted(self._items)

    def exists(self, name: str) -> bool:
        """Return whether the provided name is registered."""
        return name in self._items
