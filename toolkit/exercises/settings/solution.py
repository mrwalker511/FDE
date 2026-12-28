"""Reference answer for the settings exercise. Read it only after your tests pass."""

from __future__ import annotations

import copy
import os
import tomllib
from collections.abc import Mapping
from pathlib import Path
from typing import Any

SECRET_WORDS = ("key", "password", "secret", "token")


def _merge(base: dict[str, Any], layer: Mapping[str, Any]) -> None:
    """Merge `layer` into `base` in place. Nested tables merge; anything else replaces."""
    for key, value in layer.items():
        if isinstance(value, Mapping) and isinstance(base.get(key), dict):
            _merge(base[key], value)
        else:
            base[key] = copy.deepcopy(value)


def _coerce(raw: str, like: Any) -> Any:
    """Turn an environment string into the type of the default it replaces."""
    if isinstance(like, bool):
        lowered = raw.strip().lower()
        if lowered in ("1", "true", "yes", "on"):
            return True
        if lowered in ("0", "false", "no", "off"):
            return False
        raise ValueError(f"expected a true or false value, got {raw!r}")
    if isinstance(like, int):
        return int(raw)
    if isinstance(like, float):
        return float(raw)
    return raw


def _lookup(settings: Mapping[str, Any], path: list[str]) -> Any:
    node: Any = settings
    for part in path:
        if not isinstance(node, Mapping) or part not in node:
            return None
        node = node[part]
    return node


def load_settings(
    defaults: Mapping[str, Any],
    *,
    config_dir: str | Path | None = None,
    env: Mapping[str, str] | None = None,
    overrides: Mapping[str, Any] | None = None,
    prefix: str = "FDEKIT_",
) -> dict[str, Any]:
    env = os.environ if env is None else env
    settings: dict[str, Any] = copy.deepcopy(dict(defaults))

    if config_dir is not None:
        environment = env.get(f"{prefix}ENV", "dev")
        for name in ("default", environment):
            path = Path(config_dir) / f"{name}.toml"
            if path.is_file():
                _merge(settings, tomllib.loads(path.read_text(encoding="utf-8")))

    from_env: dict[str, Any] = {}
    for name, raw in sorted(env.items()):
        if not name.startswith(prefix) or name == f"{prefix}ENV":
            continue
        keys = name[len(prefix) :].lower().split("__")
        value = _coerce(raw, _lookup(settings, keys))
        node = from_env
        for part in keys[:-1]:
            node = node.setdefault(part, {})
        node[keys[-1]] = value
    _merge(settings, from_env)

    if overrides:
        _merge(settings, overrides)
    return settings


def masked(settings: Mapping[str, Any]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in settings.items():
        if isinstance(value, Mapping):
            result[key] = masked(value)
        elif any(word in key.lower() for word in SECRET_WORDS) and value:
            result[key] = "***"
        else:
            result[key] = value
    return result
