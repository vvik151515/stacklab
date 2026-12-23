"""Learner profiles (ADR 0016): kept apart, movable, resettable, and nothing lost on the way."""

from __future__ import annotations

import io
import json
import sqlite3
import zipfile
from contextlib import closing
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from stacklab.config import Config
from stacklab.server.app import create_app
from stacklab.server.context import PROFILE_HEADER
from stacklab.server.guard import TOKEN_HEADER
from stacklab.storage import backup
from stacklab.storage.profiles import FIRST_NAME, ProfileError, Profiles
from stacklab.storage.store import DB_NAME, LEGACY_DB_NAME, TABLES, Store

REPO = Path(__file__).resolve().parents[1]
FIXTURE = Path(__file__).parent / "fixtures" / "standard" / "P"


@pytest.fixture
def profiles(tmp_path: Path) -> Profiles:
    return Profiles(tmp_path / "userdata")


def _fill(s: Store) -> None:
    s.add_event("P1", "gy1", "check", {"passed": True})
    s.add_event("P1", "gy2", "check", {"passed": False})
    s.add_event("P2", "k1", "answer", {"correct": True})
    s.save_code("P1", "gy1", "print(1)")
    s.save_code("P2", "monitor", "print(2)")
    s.save_position("P1", "valtozok")
    s.save_feedback("P1", "valtozok", "Változók", "a" * 64, "clear", None, [], "")
    s.add_note("P1", "valtozok", "Változók", "az érték neve", 0, "")


def _counts(db: Path) -> dict[str, int]:
    with closing(sqlite3.connect(db)) as c:
        return {t: c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in TABLES}  # noqa: S608 - fixed names


def test_each_learner_has_their_own_data(profiles: Profiles) -> None:
    a, b = profiles.create("Anna")["id"], profiles.create("Béla")["id"]
    _fill(profiles.store(a))
    assert profiles.store(b).summary() == {"chapters": {}, "last_position": None, "projects": []}
    assert profiles.store(a).progress("P1")["code"] == {"gy1": "print(1)"}
    profiles.open(b)
    assert [p["name"] for p in profiles.all()] == ["Béla", "Anna"]  # last used first


def test_names_are_free_text_and_unique(profiles: Profiles) -> None:
    pid = profiles.create("  ../Őrs:  1  ")["id"]
    assert profiles.get(pid)["name"] == "../Őrs: 1"
    assert [d.name for d in profiles.root.iterdir()] == [pid]  # the name never becomes a path
    with pytest.raises(ProfileError, match="már van"):
        profiles.create("../őrs: 1")
    for bad in ("", "   ", "x" * 41, "a\x00b"):
        with pytest.raises(ProfileError):
            profiles.create(bad)
    assert profiles.rename(pid, "../ŐRS: 1")["name"] == "../ŐRS: 1"  # its own name, written otherwise


@pytest.mark.parametrize("pid", ["", "..", "../profiles", "0" * 11, "g" * 12, "0" * 12])
def test_an_unknown_id_reaches_no_file(profiles: Profiles, pid: str) -> None:
    profiles.create("Anna")
    assert not profiles.exists(pid)
    for action in (profiles.get, profiles.store, profiles.open, profiles.delete, profiles.export, profiles.purge):
        with pytest.raises(ProfileError):
            action(pid)


def test_a_deleted_profile_can_come_back_until_it_is_purged(profiles: Profiles) -> None:
    pid = profiles.create("Anna")["id"]
    _fill(profiles.store(pid))
    profiles.delete(pid)
    assert profiles.all() == [] and [p["name"] for p in profiles.deleted()] == ["Anna"]
    profiles.create("Anna")  # the name is free in the meantime
    assert profiles.undelete(pid)["name"] == "Anna (2)"
    assert _counts(profiles.db(pid))["events"] == 3
    profiles.delete(pid)
    profiles.purge(pid)
    assert profiles.deleted() == [] and not (profiles.trash / pid).exists()


def test_a_profile_moves_to_another_computer(profiles: Profiles, tmp_path: Path) -> None:
    pid = profiles.create("Anna")["id"]
    _fill(profiles.store(pid))
    blob = profiles.export(pid)
    elsewhere = Profiles(tmp_path / "other-computer")
    info = elsewhere.import_file(blob)
    assert info["name"] == "Anna" and info["id"] != pid
    assert elsewhere.store(info["id"]).progress("P1") == profiles.store(pid).progress("P1")
    assert elsewhere.store(info["id"]).feedback() == profiles.store(pid).feedback()
    assert elsewhere.import_file(blob)["name"] == "Anna (2)"  # never over an existing profile


def test_a_plain_backup_can_be_imported_too(profiles: Profiles) -> None:
    pid = profiles.create("Anna")["id"]
    _fill(profiles.store(pid))
    made = backup.create(profiles.db(pid))
    info = profiles.import_file((backup.folder(profiles.db(pid)) / made["name"]).read_bytes(), "Mentésből")
    assert info["counts"] == {"events": 3, "code": 2, "position": 1, "feedback": 1, "notes": 1}


def test_import_takes_the_rows_and_nothing_else(profiles: Profiles, tmp_path: Path) -> None:
    """A received database may hold a trigger or an extra table; only known rows are copied into a new file."""
    src = tmp_path / "received.sqlite"
    _fill(Store(src))
    with closing(sqlite3.connect(src)) as c, c:
        c.execute("CREATE TABLE extra (x)")
        c.execute("CREATE TRIGGER t AFTER INSERT ON events BEGIN DELETE FROM code; END")
        c.execute("DROP TABLE feedback")  # as an older version would have it
    info = profiles.import_file(src.read_bytes())
    with closing(sqlite3.connect(profiles.db(info["id"]))) as c:
        names = {r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type IN ('table', 'trigger')")}
    assert names == {"events", "code", "position", "feedback", "notes"}
    profiles.store(info["id"]).add_event("P1", "x", "run", {})
    assert _counts(profiles.db(info["id"]))["code"] == 2


def _zip(**files: bytes) -> bytes:
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        for name, data in files.items():
            z.writestr(name.replace("__", "."), data)
    return out.getvalue()


def test_import_refuses_other_and_damaged_files(profiles: Profiles) -> None:
    pid = profiles.create("Anna")["id"]
    good = profiles.export(pid)
    with zipfile.ZipFile(io.BytesIO(good)) as z:
        manifest, data = json.loads(z.read("manifest.json")), z.read(DB_NAME)
    newer = json.dumps({**manifest, "format": 99}).encode()
    cases = {
        "nem StackLab": [b"", b"hello", _zip(a__txt=b"x"), _zip(manifest__json=b"{}", learner__sqlite=data)],
        "sérült": [
            good[: len(good) // 2],
            _zip(manifest__json=json.dumps(manifest).encode(), learner__sqlite=data + b"x"),
        ],
        "újabb": [_zip(manifest__json=newer, learner__sqlite=data)],
        "fájl": [b"SQLite format 3\x00" + b"junk" * 500],
    }
    for message, blobs in cases.items():
        for blob in blobs:
            with pytest.raises(ProfileError, match=message):
                profiles.import_file(blob)
    assert [d.name for d in profiles.root.iterdir()] == [pid]  # no half-made profile is left behind


def test_data_from_before_profiles_becomes_the_first_one(profiles: Profiles) -> None:
    old = profiles.userdata / LEGACY_DB_NAME
    _fill(Store(old))
    backup.create(old, "auto")
    before = old.read_bytes()
    info = profiles.adopt_legacy()
    assert info is not None and info["name"] == FIRST_NAME
    assert _counts(profiles.db(info["id"])) == _counts(old)
    assert len(backup.list_backups(profiles.db(info["id"]))) == 1
    assert old.read_bytes() == before  # the old file stays as it was
    assert profiles.adopt_legacy() is None  # once
    profiles.delete(info["id"])
    assert profiles.adopt_legacy() is None  # a deleted profile does not come back by itself


def test_reset_scopes(profiles: Profiles) -> None:
    full = {"events": 3, "code": 2, "position": 1, "feedback": 1, "notes": 1}
    expected = {
        "item": {**full, "events": 2, "code": 1},
        "chapter": {**full, "events": 1, "code": 1, "position": 0},
        "knowledge": {**full, "events": 0},
        "everything": dict.fromkeys(full, 0),
    }
    for scope, left in expected.items():
        pid = profiles.create(scope)["id"]
        _fill(profiles.store(pid))
        profiles.store(pid).reset(scope, "P1", ["gy1"])
        assert _counts(profiles.db(pid)) == left, scope
    for bad in (("item", "P1", []), ("chapter", None, []), ("item", None, ["gy1"]), ("events", "P1", [])):
        with pytest.raises(ValueError):
            profiles.store(pid).reset(*bad)


# --- through the server ------------------------------------------------------------------


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    cfg = Config(repo_root=REPO, config_file=None, pack_roots={"P": FIXTURE}, userdata=tmp_path / "userdata")
    c = TestClient(create_app(REPO, cfg, None, 8765, token="t"), base_url="http://127.0.0.1:8765")  # noqa: S106
    c.headers[TOKEN_HEADER] = "t"
    return c


def _as(pid: str) -> dict[str, str]:
    return {PROFILE_HEADER: pid}


def test_learner_data_needs_a_chosen_profile(client: TestClient) -> None:
    assert client.get("/api/profiles").json()["profiles"] == []
    for method, path in (
        ("get", "library"),
        ("get", "chapters/P1"),
        ("get", "knowledge"),
        ("get", "backups"),
        ("get", "feedback"),
        ("get", "notes"),
        ("get", "search?q=szelet"),
    ):
        assert getattr(client, method)(f"/api/{path}").status_code == 428, path
        assert getattr(client, method)(f"/api/{path}", headers=_as("0" * 12)).status_code == 428, path


def test_two_tabs_serve_two_learners(client: TestClient) -> None:
    a, b = (client.post("/api/profiles", json={"name": n}).json()["id"] for n in ("Anna", "Béla"))
    client.put("/api/code", json={"chapter": "P1", "item": "gy1", "source": "a = 1"}, headers=_as(a))
    client.put("/api/code", json={"chapter": "P1", "item": "gy1", "source": "b = 1"}, headers=_as(b))
    for pid, code in ((a, "a = 1"), (b, "b = 1")):
        assert client.get("/api/chapters/P1", headers=_as(pid)).json()["progress"]["code"]["gy1"] == code


def test_the_list_says_where_each_learner_is(client: TestClient) -> None:
    pid = client.post("/api/profiles", json={"name": "Anna"}).json()["id"]
    assert client.get("/api/profiles").json()["profiles"][0]["last_chapter"] is None
    client.post("/api/events", json={"chapter": "P1", "item": "k1", "kind": "run"}, headers=_as(pid))
    listed = client.get("/api/profiles").json()
    assert listed["profiles"][0]["last_chapter"]["id"] == "P1" and listed["first_chapter"] == "P1"


def test_reset_can_be_undone_from_its_backup(client: TestClient) -> None:
    pid = client.post("/api/profiles", json={"name": "Anna"}).json()["id"]
    client.post(
        "/api/events",
        json={"chapter": "P1", "item": "k1", "kind": "answer", "payload": {"correct": True}},
        headers=_as(pid),
    )
    r = client.post("/api/reset", json={"scope": "knowledge"}, headers=_as(pid)).json()
    assert r["removed"] == {"events": 1} and "before-reset" in r["before"]
    assert client.get("/api/chapters/P1", headers=_as(pid)).json()["progress"]["items"] == {}
    client.post(f"/api/backups/{r['before']}/restore", headers=_as(pid))
    assert client.get("/api/chapters/P1", headers=_as(pid)).json()["progress"]["items"]["k1"]["solved"] is True
    assert client.post("/api/reset", json={"scope": "all of it"}, headers=_as(pid)).status_code == 422


def test_export_and_import_over_http(client: TestClient) -> None:
    pid = client.post("/api/profiles", json={"name": "Őrs / 1"}).json()["id"]
    r = client.get(f"/api/profile-export/{pid}?t=t", headers={TOKEN_HEADER: ""})  # a download link has no headers
    assert r.status_code == 200 and "%C5%90rs%20_%201" in r.headers["content-disposition"]
    assert client.post("/api/profiles/import", content=r.content).json()["name"] == "Őrs / 1 (2)"
    assert client.post("/api/profiles/import", content=b"nem az").status_code == 422
    assert client.get(f"/api/profile-export/{pid}").status_code == 200


def test_knowledge_over_the_chapters(client: TestClient) -> None:
    pid = client.post("/api/profiles", json={"name": "Anna"}).json()["id"]
    k = client.get("/api/knowledge", headers=_as(pid)).json()
    assert k["measured"] == 0 and k["mastered"] == 0 and k["sides"] > 0
    assert [c["id"] for c in k["chapters"]] == ["P1"]
