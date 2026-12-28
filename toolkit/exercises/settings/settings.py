"""Week 2 exercise: layered settings.

Write `load_settings`, which builds one settings dict from four layers. Each layer overrides
the one before it:

1. `defaults`: a dict in code.
2. TOML files in `config_dir`: `default.toml`, then `<environment>.toml`, where the
   environment comes from the `FDEKIT_ENV` variable (default "dev"). Skip a file that
   doesn't exist. Nested tables merge key by key.
3. Environment variables that start with `prefix`, read from `env`, or from `os.environ`
   when `env` is None. The rest of the name, lowercased, is the key, and `__` means one
   level down: `FDEKIT_DB__HOST` sets settings["db"]["host"].
   `FDEKIT_ENV` itself is not a setting. A value replacing a bool, int or float default
   becomes that type ("true", "1", "yes" and "on" are True; "false", "0", "no" and "off"
   are False; anything else raises ValueError).
4. `overrides`: a dict passed in code. Nested dicts merge too.

Never change `defaults` or `overrides` in place.

Then write `masked`, which returns a copy of the settings with the value of every key that
contains "key", "password", "secret" or "token" (any case, at any depth) replaced by "***",
unless the value is empty. It's what you print when you need to see what the app resolved.

Run the tests from toolkit/:  uv run pytest exercises/settings
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from typing import Any


def load_settings(
    defaults: Mapping[str, Any],
    *,
    config_dir: str | Path | None = None,
    env: Mapping[str, str] | None = None,
    overrides: Mapping[str, Any] | None = None,
    prefix: str = "FDEKIT_",
) -> dict[str, Any]:
    raise NotImplementedError("write load_settings")


def masked(settings: Mapping[str, Any]) -> dict[str, Any]:
    raise NotImplementedError("write masked")
