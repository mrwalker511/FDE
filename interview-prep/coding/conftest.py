"""Shared test setup for the coding practice set.

By default each test file loads your code from its own problem folder. Run
``pytest --solutions`` to load the reference answers from ``solutions/`` instead.
"""

from __future__ import annotations

import importlib.util
import sys
from collections.abc import Callable
from pathlib import Path
from types import ModuleType

import pytest

HERE = Path(__file__).parent
_cache: dict[Path, ModuleType] = {}


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--solutions",
        action="store_true",
        help="run the tests against the reference solutions",
    )


@pytest.fixture(scope="session")
def load(request: pytest.FixtureRequest) -> Callable[[str, str], ModuleType]:
    use_solutions = request.config.getoption("--solutions")

    def _load(test_file: str, name: str) -> ModuleType:
        folder = HERE / "solutions" if use_solutions else Path(test_file).parent
        path = folder / f"{name}.py"
        if path not in _cache:
            spec = importlib.util.spec_from_file_location(
                f"_practice_{path.stem}_{abs(hash(path))}", path
            )
            assert spec and spec.loader
            module = importlib.util.module_from_spec(spec)
            sys.modules[spec.name] = module  # dataclasses need the module registered
            spec.loader.exec_module(module)
            _cache[path] = module
        return _cache[path]

    return _load
