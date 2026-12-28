from __future__ import annotations

import io
import json
import logging
import threading
from collections.abc import Callable
from types import ModuleType
from typing import Any

import pytest


@pytest.fixture
def mod(load: Callable[[str, str], ModuleType]) -> ModuleType:
    return load(__file__, "logs")


def lines(stream: io.StringIO) -> list[dict[str, Any]]:
    return [json.loads(line) for line in stream.getvalue().splitlines()]


def test_one_json_object_per_line(mod: ModuleType) -> None:
    out = io.StringIO()
    log = mod.get_logger("ex.basic", stream=out)
    log.info("first")
    log.warning("second")
    first, second = lines(out)
    assert first["message"] == "first" and first["level"] == "INFO"
    assert second["level"] == "WARNING" and second["logger"] == "ex.basic"
    assert first["correlation_id"] is None
    assert first["time"].endswith("+00:00")


def test_extra_fields_are_top_level(mod: ModuleType) -> None:
    out = io.StringIO()
    log = mod.get_logger("ex.fields", stream=out)
    log.info("classified", extra={"fields": {"case_id": "d-001", "latency_ms": 12}})
    (line,) = lines(out)
    assert line["case_id"] == "d-001" and line["latency_ms"] == 12


def test_level_filters_lines(mod: ModuleType) -> None:
    out = io.StringIO()
    log = mod.get_logger("ex.level", stream=out, level=logging.WARNING)
    log.info("hidden")
    log.error("shown")
    assert [line["message"] for line in lines(out)] == ["shown"]


def test_correlation_id_follows_the_block_and_nests(mod: ModuleType) -> None:
    out = io.StringIO()
    log = mod.get_logger("ex.cid", stream=out)
    with mod.correlation("req-1") as cid:
        assert cid == "req-1"
        log.info("outer")
        with mod.correlation() as inner:
            assert inner and inner != "req-1"
            assert mod.current_correlation_id() == inner
            log.info("inner")
        log.info("outer again")
    log.info("outside")
    ids = [line["correlation_id"] for line in lines(out)]
    assert ids[0] == "req-1" and ids[2] == "req-1"
    assert ids[1] not in (None, "req-1")
    assert ids[3] is None
    assert mod.current_correlation_id() is None


def test_threads_keep_their_own_id(mod: ModuleType) -> None:
    seen: dict[str, str | None] = {}

    def work(name: str) -> None:
        with mod.correlation(name):
            barrier.wait()
            seen[name] = mod.current_correlation_id()

    barrier = threading.Barrier(2)
    threads = [threading.Thread(target=work, args=(n,)) for n in ("a", "b")]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert seen == {"a": "a", "b": "b"}


def test_calling_twice_does_not_duplicate_lines(mod: ModuleType) -> None:
    out = io.StringIO()
    mod.get_logger("ex.twice", stream=out)
    log = mod.get_logger("ex.twice", stream=out)
    log.info("once")
    assert len(lines(out)) == 1


def test_lines_do_not_reach_the_root_logger(
    mod: ModuleType, caplog: pytest.LogCaptureFixture
) -> None:
    log = mod.get_logger("ex.root", stream=io.StringIO())
    with caplog.at_level(logging.INFO):
        log.info("private")
    assert "private" not in caplog.text
