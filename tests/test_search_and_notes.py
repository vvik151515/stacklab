"""Search and notes (ADR 0023): accents and endings do not matter, answers stay hidden, notes stay the learner's."""

from __future__ import annotations

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from stacklab.config import Config
from stacklab.core.parse import parse_chapter
from stacklab.server import search
from stacklab.server.app import create_app
from stacklab.server.content import Library
from stacklab.server.context import PROFILE_HEADER
from stacklab.server.guard import TOKEN_HEADER
from stacklab.storage.store import Store

REPO = Path(__file__).resolve().parents[1]
PACKS = {p: REPO / "content" / "packs" / p for p in ("P", "F")}

TEXT = """\
## Szótárak bejárása

A szótár kulcsokat rendel értékekhez.

```python id=ex1
print("arvizturo")
```

```output for=ex1
rejtettkimenet
```

:::prediction for=ex1
joslatkerdes
:::

:::exercise id=gy1
Írj programot, amely **megszámol** valamit.
:::

:::hint for=gy1 level=1
rejtettsegitseg
:::

:::solution for=gy1
rejtettmegoldas

```python solves=gy1
rejtettkod = 1
```
:::

:::check id=k1
rejtettkerdes
- [x] igen
- [ ] nem
:::

### Egész osztás

A `//` jel lefelé kerekít.
"""


def index() -> search.Index:
    return search.Index(search.passages("P1", parse_chapter(TEXT).body.to_dict()))


@pytest.mark.parametrize(
    ("query", "anchor", "kind"),
    [
        ("szotar", "szotarak-bejarasa", "text"),  # no accents, only the beginning of the word
        ("SZÓTÁRAK kulcs", "szotarak-bejarasa", "text"),
        ("árvíztűrő", "kod-ex1", "example"),
        ("megszámol", "feladat-gy1", "exercise"),
        ("lefelé kerekít", "egesz-osztas", "text"),
        ("//", "egesz-osztas", "text"),
    ],
)
def test_search_finds_the_place_to_jump_to(query: str, anchor: str, kind: str) -> None:
    hits, loose = index().find(query)
    assert (hits[0]["anchor"], hits[0]["kind"], loose) == (anchor, kind, False)
    assert search.MARK[0] in hits[0]["snippet"]


def test_a_longer_form_finds_the_shorter_word() -> None:
    hits, loose = index().find("kulcsokhoz")
    assert loose and hits[0]["anchor"] == "szotarak-bejarasa"
    whole, _ = search.Index([search.Passage("", "a szótár", "P1", "a", "A", "text")]).find("szótárakból")
    assert whole  # „szótár” is shorter than what cutting three letters leaves


@pytest.mark.parametrize("word", ["kimenet", "segitseg", "megoldas", "kod", "kerdes"])
def test_search_does_not_reveal_what_the_reader_hides(word: str) -> None:
    assert index().find(f"rejtett{word}") == ([], True)


@pytest.mark.parametrize("query", ['"', "a AND", "NEAR(", "*", "^x", "body:kulcs", "'; --", " "])
def test_any_text_is_a_valid_query(query: str) -> None:
    index().find(query)


def test_every_anchor_of_the_real_chapters_leads_somewhere() -> None:
    library = Library.load(REPO, Config(repo_root=REPO, config_file=None, pack_roots=PACKS, userdata=None))
    found = search.Search(library)._collect(library.sources())
    assert {p.kind for p in found} == {"text", "example", "exercise", "term"}
    assert all(p.anchor and p.section for p in found), [p for p in found if not p.anchor or not p.section][:3]
    terms = [p.title for p in found if p.kind == "term"]
    assert len(terms) > 100


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    cfg = Config(repo_root=REPO, config_file=None, pack_roots=PACKS, userdata=tmp_path / "userdata")
    c = TestClient(create_app(REPO, cfg, None, 8765, token="t"), base_url="http://127.0.0.1:8765")  # noqa: S106
    c.headers[TOKEN_HEADER] = "t"
    c.headers[PROFILE_HEADER] = c.post("/api/profiles", json={"name": "Teszt"}).json()["id"]
    return c


NOTE = {"chapter": "P2", "section": "formazott-kimenet-f-string", "title": "Formázott kimenet: f-string"}


def test_search_puts_own_notes_first_then_the_definition(client: TestClient) -> None:
    own = client.post("/api/notes", json={**NOTE, "text": "A szeletelés vége nincs benne."}).json()
    hits = client.get("/api/search", params={"q": "szelet"}).json()["hits"]
    assert [h["kind"] for h in hits[:2]] == ["note", "term"]
    assert hits[0]["number"] == 2 and hits[0]["anchor"] == f"jegyzet-{own['id']}"
    assert any(h["chapter"] == "P2" and h["kind"] == "text" for h in hits)


@pytest.mark.parametrize("query", ["kulcs", "kulcsokról", "szótárakból", "függvényről", "CSV-ről"])
def test_the_term_asked_for_comes_before_its_relatives(client: TestClient, query: str) -> None:
    first = client.get("/api/search", params={"q": query}).json()["hits"][0]
    assert first["kind"] == "term" and query.startswith(first["title"].partition(" (")[0])


def test_a_word_that_only_begins_like_a_term_does_not_bring_it_up(client: TestClient) -> None:
    hits = client.get("/api/search", params={"q": "magyar"}).json()["hits"]
    assert hits and not any(h["kind"] == "term" and h["title"].partition(" (")[0] == "mag" for h in hits)


def test_the_longest_name_in_the_query_comes_first(client: TestClient) -> None:
    hits = client.get("/api/search", params={"q": "karakterláncokból"}).json()["hits"]
    names = [h["title"].partition(" (")[0] for h in hits if h["kind"] == "term"]
    assert names[:2] == ["karakterlánc", "karakter"]


def test_notes_round_trip(client: TestClient) -> None:
    later = client.post("/api/notes", json={**NOTE, "quote": "két tizedes", "nth": 1, "text": " kerekít\nis "}).json()
    first = client.post("/api/notes", json={**NOTE, "chapter": "P1", "section": "a", "title": "A", "quote": "x"}).json()
    assert (later["text"], later["nth"]) == ("kerekít\nis", 1)
    every = client.get("/api/notes").json()
    assert [n["id"] for n in every["notes"]] == [first["id"], later["id"]]  # along the learning path
    assert "> két tizedes\n\nkerekít\nis\n" in every["text"]
    assert [n["id"] for n in client.get("/api/notes", params={"chapter": "P2"}).json()["notes"]] == [later["id"]]
    assert client.put(f"/api/notes/{later['id']}", json={"text": ""}).json()["text"] == ""  # stays as a highlight
    assert client.delete(f"/api/notes/{later['id']}").status_code == 200
    assert client.delete(f"/api/notes/{later['id']}").status_code == 404
    assert client.put(f"/api/notes/{later['id']}", json={"text": "x"}).status_code == 404


def test_an_empty_note_is_refused(client: TestClient) -> None:
    assert client.post("/api/notes", json={**NOTE, "text": "  "}).status_code == 422
    assert client.post("/api/notes", json={**NOTE, "chapter": "P99", "text": "x"}).status_code == 404
    own = client.post("/api/notes", json={**NOTE, "text": "x"}).json()
    assert client.put(f"/api/notes/{own['id']}", json={"text": " "}).status_code == 422


def test_only_a_clean_slate_removes_the_notes(tmp_path: Path) -> None:
    store = Store(tmp_path / "a.sqlite")
    store.add_note("P1", "s", "S", "", 0, "saját szöveg")
    for scope in ("item", "chapter", "knowledge"):
        store.reset(scope, "P1", ["gy1"])
        assert len(store.notes()) == 1, scope
    assert store.reset("everything")["notes"] == 1 and store.notes() == []
