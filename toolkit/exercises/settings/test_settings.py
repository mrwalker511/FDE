from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from types import ModuleType

import pytest

DEFAULTS = {
    "model": "claude-opus-5-6",
    "log_format": "console",
    "timeout_s": 30.0,
    "max_retries": 2,
    "trace": False,
    "db": {"host": "localhost", "port": 5432},
}


@pytest.fixture
def mod(load: Callable[[str, str], ModuleType]) -> ModuleType:
    return load(__file__, "settings")


def write_config(tmp_path: Path, name: str, text: str) -> Path:
    (tmp_path / f"{name}.toml").write_text(text, encoding="utf-8")
    return tmp_path


def test_defaults_alone(mod: ModuleType) -> None:
    assert mod.load_settings(DEFAULTS, env={}) == DEFAULTS


def test_does_not_change_the_defaults(mod: ModuleType) -> None:
    before = {"db": {"host": "localhost"}}
    mod.load_settings(before, env={"FDEKIT_DB__HOST": "db.internal"})
    assert before == {"db": {"host": "localhost"}}


def test_files_override_defaults_and_nested_tables_merge(mod: ModuleType, tmp_path: Path) -> None:
    write_config(tmp_path, "default", 'log_format = "json"\n[db]\nhost = "db.dev"\n')
    settings = mod.load_settings(DEFAULTS, config_dir=tmp_path, env={})
    assert settings["log_format"] == "json"
    assert settings["db"] == {"host": "db.dev", "port": 5432}


def test_environment_file_comes_after_default_file(mod: ModuleType, tmp_path: Path) -> None:
    write_config(tmp_path, "default", 'log_format = "json"\nmodel = "a"\n')
    write_config(tmp_path, "prod", 'model = "b"\n')
    settings = mod.load_settings(DEFAULTS, config_dir=tmp_path, env={"FDEKIT_ENV": "prod"})
    assert settings["model"] == "b"
    assert settings["log_format"] == "json"
    assert "env" not in settings


def test_missing_files_are_skipped(mod: ModuleType, tmp_path: Path) -> None:
    assert mod.load_settings(DEFAULTS, config_dir=tmp_path / "nowhere", env={}) == DEFAULTS


def test_environment_variables_override_files(mod: ModuleType, tmp_path: Path) -> None:
    write_config(tmp_path, "default", 'log_format = "json"\n')
    env = {"FDEKIT_LOG_FORMAT": "console", "FDEKIT_DB__HOST": "db.internal", "HOME": "/home/x"}
    settings = mod.load_settings(DEFAULTS, config_dir=tmp_path, env=env)
    assert settings["log_format"] == "console"
    assert settings["db"] == {"host": "db.internal", "port": 5432}
    assert "home" not in settings


def test_environment_values_take_the_default_type(mod: ModuleType) -> None:
    env = {
        "FDEKIT_MAX_RETRIES": "5",
        "FDEKIT_TIMEOUT_S": "12.5",
        "FDEKIT_TRACE": "yes",
        "FDEKIT_DB__PORT": "6543",
        "FDEKIT_NEW_THING": "7",
    }
    settings = mod.load_settings(DEFAULTS, env=env)
    assert settings["max_retries"] == 5
    assert settings["timeout_s"] == 12.5
    assert settings["trace"] is True
    assert settings["db"]["port"] == 6543
    assert settings["new_thing"] == "7"


def test_bad_bool_raises(mod: ModuleType) -> None:
    with pytest.raises(ValueError):
        mod.load_settings(DEFAULTS, env={"FDEKIT_TRACE": "maybe"})


def test_code_overrides_win(mod: ModuleType) -> None:
    env = {"FDEKIT_LOG_FORMAT": "json", "FDEKIT_DB__HOST": "db.internal"}
    overrides = {"log_format": "console", "db": {"port": 1}}
    settings = mod.load_settings(DEFAULTS, env=env, overrides=overrides)
    assert settings["log_format"] == "console"
    assert settings["db"] == {"host": "db.internal", "port": 1}
    assert overrides == {"log_format": "console", "db": {"port": 1}}


def test_reads_the_real_environment_by_default(
    mod: ModuleType, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("FDEKIT_LOG_FORMAT", "json")
    assert mod.load_settings(DEFAULTS)["log_format"] == "json"


def test_custom_prefix(mod: ModuleType) -> None:
    settings = mod.load_settings({"model": "a"}, env={"ACME_MODEL": "b"}, prefix="ACME_")
    assert settings["model"] == "b"


def test_masked_hides_secrets_at_any_depth(mod: ModuleType) -> None:
    settings = {
        "model": "claude-opus-5-6",
        "api_key": "sk-123",
        "empty_token": "",
        "db": {"host": "h", "Password": "hunter2"},
    }
    shown = mod.masked(settings)
    assert shown == {
        "model": "claude-opus-5-6",
        "api_key": "***",
        "empty_token": "",
        "db": {"host": "h", "Password": "***"},
    }
    assert settings["api_key"] == "sk-123"
