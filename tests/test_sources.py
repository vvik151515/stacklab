"""The live source check: an excerpt must stand in the section it cites."""

from __future__ import annotations

from pathlib import Path

import pytest

from stacklab.qa import sources

PAGE = """<html><head><title>x</title><script>var q = "never quoted";</script></head><body>
<h1 id="top">Guide</h1>
<section id="range"><h2>Ranges<a href="#range">¶</a></h2>
<p>The <code>stop</code> value is <em>not</em> included.</p>
<table><tr><td>2</td><td>Critical</td></tr></table></section>
<section id="round"><h2>Rounding</h2><p>Half goes to the even choice.</p></section>
<pre><span id="page-1">1</span> first rule <a id="section-2.3">2.3</a> labels <a id="section-2.3.1">2.3.1</a> digits
<a id="section-2.4">2.4</a> hyphens <span id="page-2">2</span> end</pre>
</body></html>"""


@pytest.mark.parametrize(
    ("anchor", "excerpt", "outcome"),
    [
        ("range", 'The "stop" value is *not* included.', sources.IN_SECTION),  # markup differs, the words do not
        ("range", "2 | Critical", sources.IN_SECTION),
        ("range", "The stop value ... Critical", sources.IN_SECTION),
        ("range", "The stop value is included.", sources.MISSING),
        ("range", "Half goes to the even choice.", sources.ON_PAGE),
        ("", "Half goes to the even choice.", sources.IN_SECTION),
        ("nowhere", "Half goes to the even choice.", sources.NO_ANCHOR),
        ("section-2.3", "digits", sources.IN_SECTION),
        ("section-2.3", "hyphens", sources.ON_PAGE),
        ("page-1", "hyphens", sources.IN_SECTION),
        ("page-1", "end", sources.ON_PAGE),
        ("", "never quoted", sources.MISSING),
        ("range", "", sources.MISSING),
    ],
)
def test_where_an_excerpt_is(anchor: str, excerpt: str, outcome: str) -> None:
    assert sources.judge(PAGE, True, anchor, excerpt, docstring=False) == outcome


def test_a_docstring_quote_only_needs_its_section() -> None:
    assert sources.judge(PAGE, True, "round", "default a space.", docstring=True) == sources.DOCSTRING
    assert sources.judge(PAGE, True, "gone", "default a space.", docstring=True) == sources.NO_ANCHOR


def _claims(excerpt: str) -> dict[str, object]:
    url = "https://example.org/guide#range"
    return {
        "c1": {"evidence": [{"type": "external-doc", "url": url, "excerpt": excerpt}, {"type": "run", "example": "e"}]},
        "c2": {"evidence": [{"type": "external-doc", "url": "https://example.org/down", "excerpt": "x"}]},
    }


def test_the_record_counts_only_the_excerpts_it_compared(tmp_path: Path) -> None:
    asked: list[str] = []

    def get(url: str) -> sources.Fetched:
        asked.append(url)
        return sources.Fetched(PAGE) if url.endswith("guide") else sources.Fetched(None, error="timed out")

    claims = _claims("not included")
    assert sources.recorded(tmp_path, claims)["checked"] is None
    rows = sources.check(sources.cited(claims), get)
    assert [r["outcome"] for r in rows] == [sources.IN_SECTION, sources.UNREACHABLE]
    assert sorted(asked) == ["https://example.org/down", "https://example.org/guide"]
    sources.write(tmp_path, rows)
    now = sources.recorded(tmp_path, claims)
    assert (now["total"], now["found"], now["problems"], now["not_compared"]) == (2, 1, 1, 0)
    changed = sources.recorded(tmp_path, _claims("another excerpt"))
    assert (changed["found"], changed["not_compared"]) == (0, 1)


def test_an_unreachable_page_does_not_erase_an_earlier_confirmation(tmp_path: Path) -> None:
    claims = _claims("not included")
    first = {
        "https://example.org/guide": sources.Fetched(PAGE),
        "https://example.org/down": sources.Fetched("<p>gone</p>"),
    }
    rows = sources.check(sources.cited(claims), first.__getitem__)
    sources.write(tmp_path, rows, "2026-01-05")
    down = sources.check(sources.cited(claims), lambda url: sources.Fetched(None, error="timed out"))
    for day in ("2026-02-01", "2026-03-01"):
        sources.write(tmp_path, down, day)
        now = sources.recorded(tmp_path, claims)
        assert (now["found"], now["problems"]) == (1, 1)  # c2 was never on the page
        assert now["checked"] == "2026-01-05"  # the date of the oldest comparison that counts

    changed = _claims("another excerpt")
    sources.write(tmp_path, sources.check(sources.cited(changed), lambda url: sources.Fetched(None)), "2026-03-01")
    assert sources.recorded(tmp_path, changed)["found"] == 0


def test_only_https_is_read_and_the_request_names_nobody() -> None:
    assert sources.fetch("file:///etc/passwd").text is None
    assert "stacklab" not in sources.AGENT.lower()
