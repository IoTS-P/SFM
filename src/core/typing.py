"""Reusable typing aliases for the Semantic File Manager core layer."""

from __future__ import annotations

from typing import Any

type JSONValue = dict[str, Any] | list[Any] | str | int | float | bool | None
type ConfigMapping = dict[str, Any]
