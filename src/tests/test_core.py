from __future__ import annotations

import logging
from pathlib import Path

from src.core.config import ConfigManager, get_config_manager, load_config
from src.core.exceptions import ConfigError, PipelineError, RegistryError, ValidationError
from src.core.logger import configure_logging, get_logger
from src.core.registry import Registry


def test_config_manager_loads_yaml_and_env(tmp_path: Path) -> None:
    config_path = tmp_path / "settings.yaml"
    config_path.write_text("app:\n  name: demo\n", encoding="utf-8")
    env_path = tmp_path / ".env"
    env_path.write_text("APP_ENV=testing\n", encoding="utf-8")

    manager = ConfigManager(config_path=config_path, env_path=env_path)

    assert manager.get("app.name") == "demo"
    assert manager.get("env.APP_ENV") == "testing"
    assert manager.get("missing", default="fallback") == "fallback"

    reloaded = manager.reload()
    assert reloaded["app"]["name"] == "demo"


def test_logger_is_configurable(tmp_path: Path) -> None:
    logger = get_logger("core.test", log_level="DEBUG", log_dir=tmp_path)
    assert logger.level == logging.DEBUG
    assert logger.name == "core.test"

    configure_logging(log_level="WARNING", log_dir=tmp_path)
    root_logger = logging.getLogger()
    assert root_logger.level == logging.WARNING


def test_registry_supports_lifecycle() -> None:
    registry = Registry[str]()
    registry.register("alpha", "one")
    assert registry.exists("alpha") is True
    assert registry.get("alpha") == "one"
    assert registry.list() == ["alpha"]

    registry.unregister("alpha")
    assert registry.exists("alpha") is False


def test_core_exceptions_are_distinct() -> None:
    assert issubclass(ConfigError, Exception)
    assert issubclass(ValidationError, Exception)
    assert issubclass(PipelineError, Exception)
    assert issubclass(RegistryError, Exception)


def test_module_level_helpers() -> None:
    manager = get_config_manager()
    assert isinstance(manager, ConfigManager)
    data = load_config()
    assert isinstance(data, dict)
