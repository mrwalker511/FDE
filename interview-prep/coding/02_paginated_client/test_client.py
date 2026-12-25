import pytest


@pytest.fixture
def m(load):
    return load(__file__, "client")


def make_api(pages):
    """pages: dict of cursor -> (item ids, next cursor). The first page's cursor is None."""

    calls = []

    def fetch(cursor):
        calls.append(cursor)
        ids, nxt = pages[cursor]
        return {
            "items": [{"id": i, "name": f"provider {i}"} for i in ids],
            "next_cursor": nxt,
        }

    return fetch, calls


def flaky(fetch, failures):
    """Wrap fetch so that the listed exceptions are raised first, in order."""

    queue = list(failures)

    def wrapped(cursor):
        if queue:
            raise queue.pop(0)
        return fetch(cursor)

    return wrapped


THREE_PAGES = {None: ([1, 2], "p2"), "p2": ([3, 4], "p3"), "p3": ([5], None)}


# Stage 1: follow the cursor


def test_stage1_single_page(m):
    fetch, _ = make_api({None: ([1, 2], None)})
    assert [i["id"] for i in m.fetch_all(fetch)] == [1, 2]


def test_stage1_follows_cursors_in_order(m):
    fetch, calls = make_api(THREE_PAGES)
    assert [i["id"] for i in m.fetch_all(fetch)] == [1, 2, 3, 4, 5]
    assert calls == [None, "p2", "p3"]


def test_stage1_empty_result(m):
    fetch, _ = make_api({None: ([], None)})
    assert m.fetch_all(fetch) == []


# Stage 2: retry transient errors with backoff


def test_stage2_retries_with_exponential_backoff(m):
    fetch, _ = make_api(THREE_PAGES)
    sleeps = []
    wrapped = flaky(fetch, [m.TransientError(), m.TransientError()])
    result = m.fetch_all(wrapped, sleep=sleeps.append, base_delay=0.5)
    assert [i["id"] for i in result] == [1, 2, 3, 4, 5]
    assert sleeps == [0.5, 1.0]


def test_stage2_gives_up_after_max_retries(m):
    fetch, _ = make_api(THREE_PAGES)
    wrapped = flaky(fetch, [m.TransientError()] * 4)
    with pytest.raises(m.TransientError):
        m.fetch_all(wrapped, max_retries=3, sleep=lambda s: None)


def test_stage2_retry_count_resets_per_page(m):
    fetch, _ = make_api(THREE_PAGES)
    failures_per_call = {None: 3, "p2": 3, "p3": 3}

    def wrapped(cursor):
        if failures_per_call[cursor] > 0:
            failures_per_call[cursor] -= 1
            raise m.TransientError()
        return fetch(cursor)

    result = m.fetch_all(wrapped, max_retries=3, sleep=lambda s: None)
    assert len(result) == 5


def test_stage2_other_errors_are_not_retried(m):
    calls = []

    def fetch(cursor):
        calls.append(cursor)
        raise ValueError("bad request")

    with pytest.raises(ValueError):
        m.fetch_all(fetch, sleep=lambda s: None)
    assert calls == [None]


# Stage 3: respect rate limits


def test_stage3_waits_retry_after_and_does_not_use_up_retries(m):
    fetch, _ = make_api(THREE_PAGES)
    sleeps = []
    wrapped = flaky(
        fetch,
        [m.RateLimited(7), m.RateLimited(7), m.RateLimited(7), m.TransientError()],
    )
    result = m.fetch_all(wrapped, max_retries=1, sleep=sleeps.append, base_delay=0.5)
    assert len(result) == 5
    assert sleeps == [7, 7, 7, 0.5]


# Stage 4: duplicates and resuming


def test_stage4_drops_duplicate_ids_across_pages(m):
    fetch, _ = make_api({None: ([1, 2, 3], "p2"), "p2": ([3, 4], None)})
    assert [i["id"] for i in m.fetch_all(fetch)] == [1, 2, 3, 4]


def test_stage4_reports_each_next_cursor(m):
    fetch, _ = make_api(THREE_PAGES)
    checkpoints = []
    m.fetch_all(fetch, on_page=checkpoints.append)
    assert checkpoints == ["p2", "p3", None]


def test_stage4_resumes_from_a_saved_cursor(m):
    fetch, calls = make_api(THREE_PAGES)
    result = m.fetch_all(fetch, start_cursor="p2")
    assert [i["id"] for i in result] == [3, 4, 5]
    assert calls == ["p2", "p3"]
