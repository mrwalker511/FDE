"""Shared setup for the toolkit exercises (weeks 2 to 4 of the course).

Each test file loads your code from its own folder. Run ``pytest exercises --solutions``
to load each folder's ``solution.py`` instead, which is how CI keeps the references correct.
"""

from __future__ import annotations

import importlib.util
import sys
from collections.abc import Callable
from pathlib import Path
from types import ModuleType

import pytest

_cache: dict[Path, ModuleType] = {}


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--solutions", action="store_true", help="run the tests against solution.py")


@pytest.fixture(scope="session")
def load(request: pytest.FixtureRequest) -> Callable[[str, str], ModuleType]:
    use_solutions = bool(request.config.getoption("--solutions"))

    def _load(test_file: str, name: str) -> ModuleType:
        folder = Path(test_file).parent
        path = folder / ("solution.py" if use_solutions else f"{name}.py")
        if path not in _cache:
            spec = importlib.util.spec_from_file_location(
                f"_exercise_{folder.name}_{path.stem}", path
            )
            assert spec and spec.loader
            module = importlib.util.module_from_spec(spec)
            sys.modules[spec.name] = module  # dataclasses look the module up here
            spec.loader.exec_module(module)
            _cache[path] = module
        return _cache[path]

    return _load
