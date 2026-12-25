import pytest


@pytest.fixture
def m(load):
    return load(__file__, "chunker")


POLICY = (
    "Lumbar spine MRI requires six weeks of conservative therapy.\n"
    "\n"
    "Conservative therapy means physical therapy or medication.\n"
    "\n"
    "\n"
    "Red flags such as fever or weight loss skip the waiting period."
)


def words(s):
    return len(s.split())


# Stage 1: pack paragraphs under a word limit, as exact slices


def test_stage1_chunks_are_exact_slices(m):
    for c in m.chunk(POLICY, max_words=12):
        assert POLICY[c.start : c.end] == c.text


def test_stage1_packs_whole_paragraphs_greedily(m):
    chunks = m.chunk(POLICY, max_words=17)
    assert [words(c.text) for c in chunks] == [16, 12]
    assert chunks[0].text.startswith("Lumbar")
    assert chunks[0].text.endswith("medication.")
    assert chunks[1].text.startswith("Red flags")


def test_stage1_one_paragraph_per_chunk_when_tight(m):
    chunks = m.chunk(POLICY, max_words=12)
    assert [c.text.split()[0] for c in chunks] == ["Lumbar", "Conservative", "Red"]


def test_stage1_splits_a_paragraph_that_is_too_long(m):
    text = "one two three four five six seven"
    chunks = m.chunk(text, max_words=3)
    assert [c.text for c in chunks] == ["one two three", "four five six", "seven"]
    assert chunks[1].start == text.index("four")


def test_stage1_empty_text(m):
    assert m.chunk("   \n\n  ", max_words=5) == []


def test_stage1_rejects_bad_limit(m):
    with pytest.raises(ValueError):
        m.chunk(POLICY, max_words=0)


# Stage 2: headings start chunks and label them


DOC = (
    "Payer A imaging policy, fictional.\n"
    "\n"
    "# Lumbar spine MRI\n"
    "\n"
    "Six weeks of therapy.\n"
    "\n"
    "## Exceptions\n"
    "\n"
    "Red flags skip the wait.\n"
    "\n"
    "Prior surgery skips the wait."
)


def test_stage2_heading_starts_a_new_chunk(m):
    chunks = m.chunk(DOC, max_words=50)
    assert [c.text.split("\n")[0] for c in chunks] == [
        "Payer A imaging policy, fictional.",
        "# Lumbar spine MRI",
        "## Exceptions",
    ]


def test_stage2_chunks_carry_their_heading(m):
    chunks = m.chunk(DOC, max_words=50)
    assert [c.heading for c in chunks] == [None, "Lumbar spine MRI", "Exceptions"]


def test_stage2_heading_carries_into_later_chunks(m):
    chunks = m.chunk(DOC, max_words=6)
    assert chunks[-1].text == "Prior surgery skips the wait."
    assert chunks[-1].heading == "Exceptions"
    for c in chunks:
        assert DOC[c.start : c.end] == c.text


# Stage 3: drop repeated boilerplate


def test_stage3_dedupe_drops_repeats_ignoring_case_and_spacing(m):
    text = (
        "This policy is fictional.\n\nMRI needs therapy first.\n\n"
        "THIS policy   is fictional.\n\nCT needs a reason."
    )
    chunks = m.dedupe(m.chunk(text, max_words=4))
    assert [c.text for c in chunks] == [
        "This policy is fictional.",
        "MRI needs therapy first.",
        "CT needs a reason.",
    ]
