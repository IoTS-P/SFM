"""Configuration management for the Semantic File Manager core layer.

The implementation centers on a singleton configuration manager that can load
YAML settings, merge environment variables from a ``.env`` file, and expose a
predictable access interface for the rest of the application.
"""

from __future__ import annotations

import os
from pathlib import Path
from threading import RLock
from typing import Any, Final

import yaml

from src.core.constants import DEFAULT_CONFIG_FILENAME, DEFAULT_ENV_FILENAME
from src.core.exceptions import ConfigError

_PROJECT_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
_DEFAULT_CONFIG_PATH: Final[Path] = _PROJECT_ROOT / "config" / DEFAULT_CONFIG_FILENAME
_DEFAULT_ENV_PATH: Final[Path] = _PROJECT_ROOT / DEFAULT_ENV_FILENAME


class ConfigManager:
    """Singleton-like configuration manager with reload support.

    Args:
        config_path: Optional YAML configuration path. When omitted, the project
            default configuration file is used.
        env_path: Optional environment file path. When omitted, the project
            default ``.env`` file is used if present.
    """

    _instance: ConfigManager | None = None
    _lock = RLock()

    def __new__(cls, *args: Any, **kwargs: Any) -> ConfigManager:
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
            return cls._instance

    def __init__(
        self,
        config_path: str | os.PathLike[str] | None = None,
        env_path: str | os.PathLike[str] | None = None,
    ) -> None:
        resolved_config_path = self._resolve_path(
            config_path or os.getenv("CONFIG_PATH"),
            _DEFAULT_CONFIG_PATH,
        )
        resolved_env_path = self._resolve_path(
            env_path or os.getenv("ENV_PATH"),
            _DEFAULT_ENV_PATH,
        )

        if not getattr(self, "_initialized", False):
            self._config_path = resolved_config_path
            self._env_path = resolved_env_path
            self._data: dict[str, Any] = {}
            self._initialized = True
            self.reload()
            return

        if self._config_path != resolved_config_path or self._env_path != resolved_env_path:
            self._config_path = resolved_config_path
            self._env_path = resolved_env_path
            self.reload()

    def _resolve_path(self, candidate: str | os.PathLike[str] | None, default: Path) -> Path:
        if candidate is None:
            return default

        path = Path(candidate)
        if not path.is_absolute():
            path = (_PROJECT_ROOT / path).resolve()
        return path

    def _load_yaml(self) -> dict[str, Any]:
        if not self._config_path.exists():
            raise ConfigError(f"Configuration file not found: {self._config_path}")

        with self._config_path.open("r", encoding="utf-8") as handle:
            loaded = yaml.safe_load(handle) or {}

        if not isinstance(loaded, dict):
            raise ConfigError("Configuration root must be a mapping")
        return loaded

    def _load_env(self) -> dict[str, str]:
        if not self._env_path.exists():
            return {}

        values: dict[str, str] = {}
        with self._env_path.open("r", encoding="utf-8") as handle:
            for raw_line in handle:
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                values[key.strip()] = value.strip().strip('"').strip("'")
        return values

    def reload(self) -> dict[str, Any]:
        """Reload the configuration from YAML and environment files."""
        data = self._load_yaml()
        env_values = self._load_env()

        for key, value in env_values.items():
            self._set_nested(data, f"env.{key.lower()}", value)

        self._data = data
        return self._data

    def get(self, key: str | None = None, default: Any = None) -> Any:
        """Return a configuration value by dot-separated key path."""
        if key is None:
            return self._data

        current: Any = self._data
        for part in (segment.lower() for segment in key.split(".")):
            if not isinstance(current, dict) or part not in current:
                return default
            current = current[part]
        return current

    def _set_nested(self, data: dict[str, Any], key: str, value: Any) -> None:
        parts = [part.lower() for part in key.split(".")]
        cursor: dict[str, Any] = data
        for part in parts[:-1]:
            next_value = cursor.get(part)
            if not isinstance(next_value, dict):
                next_value = {}
                cursor[part] = next_value
            cursor = next_value
        cursor[parts[-1]] = value

    def as_dict(self) -> dict[str, Any]:
        """Return the current config as a plain dictionary."""
        return dict(self._data)


def get_config_manager() -> ConfigManager:
    """Return the shared configuration manager instance."""
    return ConfigManager()


def load_config(config_path: str | os.PathLike[str] | None = None) -> dict[str, Any]:
    """Load the application configuration and return it as a dictionary."""
    return get_config_manager().reload()
