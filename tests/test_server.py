"""Local server: guards, chapter payload, code lab endpoints and learner data."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from stacklab.config import Config
from stacklab.server.app import create_app
from stacklab.server.context import PROFILE_HEADER
from stacklab.server.guard import TOKEN_HEADER

REPO = Path(__file__).resolve().parents[1]
FIXTURE = Path(__file__).parent / "fixtures" / "standard" / "P"
PORT = 8765
TOKEN = "test-token"  # noqa: S105 - a fixed token for the test server


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    shutil.copytree(FIXTURE, tmp_path / "P")
    checks = tmp_path / "P" / "P1" / "checks"
    checks.mkdir(exist_ok=True)
    (checks / "power_check.py").write_text(  # named unlike the exercise: the API takes the exercise id
        'def check_prints(solution, stdout):\n    """kiírja 2**64-et"""\n'
        '    assert stdout.strip() == "18446744073709551616", "a kimenet 2**64 értéke legyen"\n',
        encoding="utf-8",
    )
    md = tmp_path / "P" / "P1" / "chapter.md"
    md.write_text(
        md.read_text(encoding="utf-8").replace(
            ":::exercise id=gy1 objective=o2", ":::exercise id=gy1 objective=o2 check=power_check"
        ),
        encoding="utf-8",
    )
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text('<meta name="stacklab-token" content="__STACKLAB_TOKEN__">', encoding="utf-8")
    cfg = Config(repo_root=REPO, config_file=None, pack_roots={"P": tmp_path / "P"}, userdata=tmp_path / "userdata")
    app = create_app(REPO, cfg, dist, PORT, token=TOKEN)
    c = TestClient(app, base_url=f"http://127.0.0.1:{PORT}")
    c.headers[TOKEN_HEADER] = TOKEN
    c.headers[PROFILE_HEADER] = c.post("/api/profiles", json={"name": "Teszt"}).json()["id"]
    return c


def test_page_carries_the_session_token(client: TestClient) -> None:
    page = client.get("/olvaso/P1")
    assert page.status_code == 200
    assert f'content="{TOKEN}"' in page.text


def test_page_follows_a_rebuild(client: TestClient, tmp_path: Path) -> None:
    # a rebuild renames the hashed assets; a running server must not serve the old page
    (tmp_path / "dist" / "index.html").write_text('<script src="/assets/new.js"></script>', encoding="utf-8")
    assert "/assets/new.js" in client.get("/").text


def test_a_part_from_before_an_update_is_missing_not_the_page(client: TestClient) -> None:
    # the page loads its parts when they are needed; an old page has to learn that they are gone
    assert client.get("/assets/Reader-regi.js").status_code == 404
    assert client.get("/olvaso/P1").status_code == 200


def test_api_needs_the_token(client: TestClient) -> None:
    r = client.get("/api/library", headers={TOKEN_HEADER: "wrong"})
    assert r.status_code == 403


def test_linkable_gets_accept_the_token_as_query(client: TestClient) -> None:
    bare = TestClient(client.app, base_url=f"http://127.0.0.1:{PORT}")
    assert bare.get(f"/api/assets/P1/nev-ertek.svg?t={TOKEN}").status_code == 200
    assert bare.get("/api/assets/P1/nev-ertek.svg?t=wrong").status_code == 403
    assert bare.get(f"/api/library?t={TOKEN}").status_code == 403  # data calls need the header


def test_foreign_host_is_refused(client: TestClient) -> None:
    r = client.get("/api/library", headers={"host": "evil.example:8765"})
    assert r.status_code == 403


def test_library_lists_every_registered_chapter(client: TestClient) -> None:
    data = client.get("/api/library").json()
    ids = [c["id"] for p in data["packs"] for c in p["chapters"]]
    assert len(ids) == len(set(ids)) == 186
    p1 = next(c for p in data["packs"] for c in p["chapters"] if c["id"] == "P1")
    assert p1["available"] is True


def test_chapter_payload(client: TestClient) -> None:
    data = client.get("/api/chapters/P1").json()
    assert data["meta"]["title"] == "Értékek és változók"
    assert data["body"]["type"] == "document"
    assert set(data["glossary"]) == {"változó", "típus"}
    assert data["claims"]["c-int"]["evidence"][0]["type"] == "external-doc"
    assert data["checks"] == ["pj1", "power_check", "v1"]
    assert client.get("/api/chapters/X9").status_code == 404


def test_assets_stay_inside_the_chapter(client: TestClient) -> None:
    assert client.get("/api/assets/P1/nev-ertek.svg").status_code == 200
    assert client.get("/api/assets/P1/../glossary.yaml").status_code == 404
    assert client.get("/api/assets/P1/checks/gy1.py").status_code == 404
    assert client.get("/api/assets/P1/chapter.md").status_code == 404


def test_run_and_explain(client: TestClient) -> None:
    ok = client.post("/api/run", json={"code": "print(2**10)"}).json()
    assert ok["stdout"] == "1024\n"
    assert ok["exit_code"] == 0
    bad = client.post("/api/run", json={"code": "print(Type(5))"}).json()
    assert bad["exit_code"] == 1
    assert bad["explanation"]["type"] == "NameError"


def test_trace_endpoint(client: TestClient) -> None:
    t = client.post("/api/trace", json={"code": "a = 1\nb = a + 1\n"}).json()
    assert [(v["line"], v["rows"]) for v in t["views"]] == [(1, []), (2, [{"expr": "1 + 1", "value": "2"}])]


def test_exercise_check_is_recorded(client: TestClient) -> None:
    wrong = client.post("/api/check/P1/gy1", json={"code": "print(2*64)"}).json()
    assert wrong["passed"] is False
    assert wrong["checks"][0]["message"] == "a kimenet 2**64 értéke legyen"
    right = client.post("/api/check/P1/gy1", json={"code": "print(2**64)"}).json()
    assert right["passed"] is True
    progress = client.get("/api/chapters/P1").json()["progress"]
    assert progress["items"]["gy1"] == {"attempts": 2, "last": progress["items"]["gy1"]["last"], "solved": True}
    assert client.post("/api/check/P1/gy2", json={"code": ""}).status_code == 404


def test_learner_data_round_trip(client: TestClient) -> None:
    assert (
        client.post(
            "/api/events",
            json={"chapter": "P1", "item": "k1", "kind": "answer", "payload": {"choice": 1, "correct": False}},
        ).status_code
        == 200
    )
    assert client.post("/api/events", json={"chapter": "P1", "item": "s-valtozok", "kind": "flag"}).status_code == 200
    assert client.post("/api/events", json={"chapter": "P1", "item": "x", "kind": "delete-all"}).status_code == 422
    assert client.put("/api/code", json={"chapter": "P1", "item": "ex1", "source": "x = 6"}).status_code == 200
    assert client.put("/api/position", json={"chapter": "P1", "anchor": "valtozok"}).status_code == 200
    prog = client.get("/api/chapters/P1").json()["progress"]
    assert prog["items"]["k1"]["attempts"] == 1
    assert prog["flags"] == ["s-valtozok"]
    assert prog["code"] == {"ex1": "x = 6"}
    assert prog["position"] == "valtozok"


def test_visualisation_endpoints(client: TestClient) -> None:
    s = client.post("/api/viz/sampling", json={"tokens": ["a", "b"], "logits": [1.0, 0.0], "temperature": 0}).json()
    assert s["probs"] == [1.0, 0.0]
    assert client.post("/api/viz/sampling", json={"tokens": ["a"], "logits": [1.0, 2.0]}).status_code == 422
    t = client.post("/api/viz/tokenizer", json={"corpus": "low lower lowest", "merges": 2, "word": "lowly"}).json()
    assert t["encoded"][0] == "low"


def test_sampling_treats_null_top_k_as_off(client: TestClient) -> None:
    # the widget sent top_k: null for "no filter", and the endpoint answered 422
    body = {"tokens": ["a", "b"], "logits": [1.0, 0.0], "top_k": None}
    r = client.post("/api/viz/sampling", json=body)
    assert r.status_code == 200
    assert r.json()["params"]["top_k"] == 0


def test_word_export(client: TestClient) -> None:
    r = client.get("/api/export/P1.docx")
    assert r.status_code == 200
    assert r.content[:2] == b"PK"


def test_examples_read_chapter_data(client: TestClient, tmp_path: Path) -> None:
    data = tmp_path / "P" / "P1" / "data"
    data.mkdir()
    (data / "calls.jsonl").write_text('{"n": 1}\n{"n": 2}\n', encoding="utf-8")
    code = "import json\nprint(sum(json.loads(l)['n'] for l in open('data/calls.jsonl', encoding='utf-8')))"
    r = client.post("/api/run", json={"code": code, "chapter": "P1", "data": "data/calls.jsonl"}).json()
    assert r["stdout"] == "3\n"
    bad = client.post("/api/run", json={"code": "", "chapter": "P1", "data": "../glossary.yaml"})
    assert bad.status_code == 422
    outside = client.post("/api/run", json={"code": "", "chapter": "P1", "data": "chapter.md"})
    assert outside.status_code == 422


def test_chapter_carries_its_place_in_the_learning_path(client: TestClient, tmp_path: Path) -> None:
    p2 = tmp_path / "P" / "P2"
    shutil.copytree(tmp_path / "P" / "P1", p2)
    md = p2 / "chapter.md"
    md.write_text(md.read_text(encoding="utf-8").replace("id: P1", "id: P2", 1), encoding="utf-8")

    path = client.get("/api/chapters/P2").json()["path"]
    assert path["number"] == 2
    assert path["stage"]["id"] == "first-steps"
    assert {"id": "bi:type", "label": "type()"} in path["introduces"]
    assert path["prerequisites"][0] == {
        "id": "P1",
        "number": 1,
        "hu": path["prerequisites"][0]["hu"],
        "available": True,
    }
    thread = path["thread"]
    assert (thread["id"], thread["previous"], thread["item"]) == ("monitor", "P1", "project-monitor")
    assert thread["start"] == (tmp_path / "P" / "P1" / "projects" / "monitor.py").read_text(encoding="utf-8")
    assert thread["own_start"] is None

    # the learner's own program from the previous chapter is where the next one starts
    client.put("/api/code", json={"chapter": "P1", "item": "project-monitor", "source": "print('saját')\n"})
    assert client.get("/api/chapters/P2").json()["path"]["thread"]["own_start"] == "print('saját')\n"


def test_a_skipped_chapter_does_not_lose_the_learners_program(client: TestClient, tmp_path: Path) -> None:
    for cid in ("P2", "P3"):
        shutil.copytree(tmp_path / "P" / "P1", tmp_path / "P" / cid)
        md = tmp_path / "P" / cid / "chapter.md"
        md.write_text(md.read_text(encoding="utf-8").replace("id: P1", f"id: {cid}", 1), encoding="utf-8")
    client.put("/api/code", json={"chapter": "P1", "item": "project-monitor", "source": "print('saját')\n"})
    thread = client.get("/api/chapters/P3").json()["path"]["thread"]
    assert (thread["own_start"], thread["own_number"], thread["skipped"]) == ("print('saját')\n", 1, [2])


def test_a_project_is_checked_by_what_the_program_does(client: TestClient) -> None:
    own_names = "b = 365\nprint('Foglalt:', 100 * b / 500, '%')\n"
    assert client.post("/api/check/P1/pj1", json={"code": own_names}).json()["passed"]
    assert not client.post("/api/check/P1/pj1", json={"code": "print('semmi')"}).json()["passed"]

    lib = client.get("/api/library").json()
    assert lib["stages"][0]["chapters"][:2] == ["P1", "P2"]
    p2_entry = next(c for p in lib["packs"] for c in p["chapters"] if c["id"] == "P2")
    assert (p2_entry["number"], p2_entry["stage"]) == (2, "first-steps")


def test_learner_feedback_per_section(client: TestClient, tmp_path: Path) -> None:
    """ADR 0014: the learner's assessment, saved per section, kept in the learner database."""
    body = {"chapter": "P1", "section": "valtozok", "title": "Változók", "clarity": "partly", "difficulty": "hard"}
    saved = client.put("/api/feedback", json={**body, "problems": ["examples"], "note": "Még egy példa kellene."})
    assert saved.status_code == 200
    assert saved.json()["outdated"] is False
    # a second save replaces the current assessment but keeps the history
    client.put("/api/feedback", json={**body, "clarity": "clear", "problems": []})
    sections = client.get("/api/feedback/P1").json()["sections"]
    assert sections["valtozok"]["clarity"] == "clear"
    assert sections["valtozok"]["saves"] == 2
    every = client.get("/api/feedback").json()
    assert "- Változók: érthető; nehéz" in every["text"]
    # learner data, never in the content folder
    assert len(list((tmp_path / "userdata").glob("profiles/*/learner.sqlite"))) == 1
    assert not any(p.suffix in (".sqlite", ".json") for p in (tmp_path / "P" / "P1").glob("feedback*"))


def test_learner_feedback_shows_when_the_chapter_changed(client: TestClient, tmp_path: Path) -> None:
    client.put("/api/feedback", json={"chapter": "P1", "section": "fejezet", "title": "Az egész fejezet", "note": "ok"})
    md = tmp_path / "P" / "P1" / "chapter.md"
    md.write_text(md.read_text(encoding="utf-8") + "\nÚj mondat.\n", encoding="utf-8")
    assert client.get("/api/feedback/P1").json()["sections"]["fejezet"]["outdated"] is True
    assert "(a fejezet azóta változott)" in client.get("/api/feedback").json()["text"]


@pytest.mark.parametrize(
    "bad",
    [
        {"clarity": "great"},
        {"difficulty": "5"},
        {"problems": ["rm -rf"]},
        {},  # nothing said
        {"chapter": "NOPE", "note": "x"},
    ],
)
def test_learner_feedback_rejects_bad_input(client: TestClient, bad: dict[str, object]) -> None:
    body = {"chapter": "P1", "section": "valtozok", "title": "Változók", **bad}
    assert client.put("/api/feedback", json=body).status_code in (404, 422)


def test_chapter_payload_separates_the_kinds_of_verification(client: TestClient) -> None:
    v = client.get("/api/chapters/P1").json()["verification"]
    assert set(v) == {"automatic", "sources", "independent", "content_hash"}
    assert v["independent"]["state"] == "in_progress"
    assert v["independent"]["latest"] is None


def test_exercise_input_box_starts_with_the_check_input(client: TestClient, tmp_path: Path) -> None:
    check = tmp_path / "P" / "P1" / "checks" / "power_check.py"
    check.write_text('STDIN = "500\\n\\n"\n' + check.read_text(encoding="utf-8"), encoding="utf-8")
    (check.parent / "power_check_wrong_x.py").write_text('STDIN = "nope"\n', encoding="utf-8")
    assert client.get("/api/chapters/P1").json()["check_inputs"] == {"power_check": "500\n\n"}


def test_backups_from_the_app(client: TestClient) -> None:
    client.put("/api/feedback", json={"chapter": "P1", "section": "fejezet", "title": "Az egész fejezet", "note": "ok"})
    made = client.post("/api/backups").json()
    assert made["counts"]["feedback"] == 1
    assert [b["name"] for b in client.get("/api/backups").json()["backups"]] == [made["name"]]
    r = client.post(f"/api/backups/{made['name']}/restore")
    assert r.status_code == 200
    assert r.json()["before"].endswith("-before-restore.sqlite")
    assert client.post("/api/backups/..%2Fstacklab.sqlite/restore").status_code in (404, 405, 422)
    assert client.post("/api/backups/x.sqlite/restore").status_code == 422


def test_tests_are_graded_on_the_server(client: TestClient) -> None:
    a = client.get("/api/assessment/P1").json()
    pool = a["tests"]["items"]
    assert a["tests"]["pre"] is None
    r = client.post("/api/tests/P1/pre", json={"answers": {iid: [0] for iid in pool}})
    assert r.status_code == 200 and r.json()["total"] == len(pool)
    assert client.get("/api/assessment/P1").json()["tests"]["pre"]["done"] is True
    assert client.post("/api/tests/P1/pre", json={"answers": {"nincs": [0]}}).status_code == 422
    assert client.post("/api/tests/P1/mid", json={"answers": {}}).status_code == 404
    # a pre-test answer is not shown as an answer in the reader
    assert not client.get("/api/chapters/P1").json()["progress"]["items"]


def test_situations_open_after_practice_and_end_with_the_solution(client: TestClient, tmp_path: Path) -> None:
    shutil.copytree(REPO / "content" / "packs" / "P" / "situations", tmp_path / "P" / "situations")
    before = client.get("/api/next").json()
    assert (before["ready"], before["fresh"], before["open"]) == (0, 0, None)
    assert [s["kind"] for s in before["steps"]] == ["chapter"]
    assert client.post("/api/situations/draw").status_code == 409

    assert client.post("/api/check/P1/gy1", json={"code": "print(2**64)"}).json()["passed"]
    ready = client.get("/api/next").json()
    count = len(list((tmp_path / "P" / "situations").glob("p1_*.py")))
    assert ready["ready"] == ready["fresh"] == count
    drawn = client.post("/api/situations/draw").json()
    assert client.post("/api/situations/draw").json() == drawn  # the unfinished one comes back
    url = f"/api/situations/{drawn['situation']}/{drawn['seed']}"
    task = client.get(url).json()
    assert task["outcome"] == "open" and task["solution"] is None

    client.put("/api/code", json={"chapter": task["chapter"], "item": task["item"], "source": "# az enyém"})
    assert client.get(url).json()["code"] == "# az enyém"
    assert not client.post(f"{url}/check", json={"code": "print(1)"}).json()["passed"]
    solution = client.post(f"{url}/reveal").json()["solution"]["code"]
    assert client.post(f"{url}/check", json={"code": solution}).json()["passed"]
    after = client.get("/api/next").json()
    assert after["fresh"] == count - 1 and after["attempts"][0]["outcome"] == "revealed"  # the first outcome stands
    knowledge = client.get("/api/knowledge").json()["chapters"][0]
    assert knowledge["measured"] >= 1


def test_a_reading_task_is_settled_by_the_first_answer(client: TestClient, tmp_path: Path) -> None:
    (tmp_path / "P" / "situations").mkdir()
    shutil.copy(REPO / "content" / "packs" / "P" / "situations" / "p1_mozijegy.py", tmp_path / "P" / "situations")
    client.post("/api/check/P1/gy1", json={"code": "print(2**64)"})
    drawn = client.post("/api/situations/draw").json()
    url = f"/api/situations/{drawn['situation']}/{drawn['seed']}"
    task = client.get(url).json()
    assert task["kind"] == "read" and task["solution"] is None and task["example"] is None
    assert not client.post(f"{url}/check", json={"code": "Jegyek: 0"}).json()["passed"]
    after = client.get(url).json()
    assert after["outcome"] == "revealed" and after["solution"]["output"].startswith("Jegyek:")
    listed = client.get("/api/mistakes").json()["rows"]
    assert [(m["kind"], m["label"], m["fixed"]) for m in listed] == [("situation", task["title"], None)]


def test_the_learner_writes_down_what_a_mistake_taught(client: TestClient) -> None:
    assert client.get("/api/mistakes").json() == {"rows": [], "open": 0}
    lesson = {"chapter": "P1", "item": "gy1", "text": "A hatványozás jele két csillag."}
    assert client.post("/api/mistakes/lesson", json=lesson).status_code == 404
    client.post("/api/check/P1/gy1", json={"code": "print(2*64)"})
    row = client.get("/api/mistakes").json()["rows"][0]
    assert row["item"] == "gy1" and row["what"] and row["fixed"] is None
    assert client.post("/api/mistakes/lesson", json=lesson).json() == {"status": "ok"}
    client.post("/api/check/P1/gy1", json={"code": "print(2**64)"})
    after = client.get("/api/mistakes").json()
    assert after["open"] == 0 and after["rows"][0]["lesson"] == lesson["text"] and after["rows"][0]["fixed"]
    # the reader does not take the note for an attempt
    assert client.get("/api/chapters/P1").json()["progress"]["items"]["gy1"]["attempts"] == 2


def test_a_situation_never_given_cannot_be_opened(client: TestClient, tmp_path: Path) -> None:
    shutil.copytree(REPO / "content" / "packs" / "P" / "situations", tmp_path / "P" / "situations")
    assert client.get("/api/situations/p1-szekreny/5").status_code == 404
    assert client.post("/api/situations/p1-szekreny/5/reveal").status_code == 404


def test_a_challenge_opens_when_its_chapters_are_practised(
    client: TestClient, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from stacklab.server.coach import Coach

    empty = client.get("/api/challenges").json()
    assert (empty["ready"], empty["total"]) == (0, 0)
    (tmp_path / "P" / "challenges").mkdir()
    shutil.copy(REPO / "content" / "packs" / "P" / "challenges" / "p3_parkolohaz.py", tmp_path / "P" / "challenges")
    locked = client.get("/api/challenges").json()
    assert (locked["ready"], locked["total"], locked["needs"]) == (0, 1, [1, 2, 3])
    assert client.post("/api/challenges/draw").status_code == 409

    monkeypatch.setattr(Coach, "open_challenges", lambda self, states: list(self.challenges.values()))
    assert "challenge" in [s["kind"] for s in client.get("/api/next").json()["steps"]]
    drawn = client.post("/api/challenges/draw").json()
    assert client.post("/api/challenges/draw").json() == drawn
    url = f"/api/challenges/{drawn['challenge']}/{drawn['seed']}"
    view = client.get(url).json()
    assert view["review"] is None and view["help"] == [] and view["result"] == "open"

    night = {"stdin": "23:55\n0:05", "expected": "Parkolási idő: 0 óra 10 perc\nFizetendő: 0 Ft"}
    assert client.post(f"{url}/trial", json={**night, "expected": "0"}).json() == {"verdict": "wrong", "catches": 0}
    assert client.post(f"{url}/trial", json=night).json()["catches"] >= 1
    assert [t["verdict"] for t in client.get(url).json()["trials"]] == ["right"]
    assert client.post(f"{url}/trials", json={"code": "print(1)"}).json()[0]["passed"] is False
    assert not client.post(f"{url}/check", json={"code": "print(1)"}).json()["passed"]

    helped = client.post(f"{url}/hint").json()
    assert (helped["hints"], len(helped["help"]), helped["review"]) == (1, 1, None)
    done = client.post(f"{url}/reveal").json()
    assert any(m["caught"] for m in done["review"]["mistakes"])
    after = client.get("/api/challenges").json()
    assert after["first"] == {"alone": 0, "helped": 0, "revealed": 1} and after["fresh"] == 0
    # neither the estimates nor the list of mistakes take a challenge for evidence about one objective
    assert client.get("/api/mistakes").json()["rows"] == []
    assert client.get("/api/knowledge").json()["measured"] == 0
    assert client.get("/api/challenges/p3-parkolohaz/999999999").status_code == 404


def test_only_a_solved_exercise_can_be_written_again(client: TestClient) -> None:
    good = {"code": "print(2**64)\n"}
    assert client.post("/api/rebuild/P1/gy1", json=good).status_code == 404
    assert client.post("/api/check/P1/gy1", json=good).json()["passed"]
    assert client.post("/api/rebuild/P1/nincs", json=good).status_code == 404
    assert client.post("/api/rebuild/P1/gy1", json={"code": "print(1)\n"}).json()["passed"] is False
    assert client.post("/api/rebuild/P1/gy1", json=good).json()["passed"]
    assert client.get("/api/chapters/P1").json()["progress"]["items"]["gy1"]["attempts"] == 1


def _chapters(tmp_path: Path, pack: str) -> TestClient:
    """A learner with the real chapters of one pack."""
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text("", encoding="utf-8")
    packs = {pack: REPO / "content" / "packs" / pack}
    cfg = Config(repo_root=REPO, config_file=None, pack_roots=packs, userdata=tmp_path / "userdata")
    c = TestClient(create_app(REPO, cfg, dist, PORT, token=TOKEN), base_url=f"http://127.0.0.1:{PORT}")
    c.headers[TOKEN_HEADER] = TOKEN
    c.headers[PROFILE_HEADER] = c.post("/api/profiles", json={"name": "Teszt"}).json()["id"]
    return c


def test_a_case_with_files_is_judged_and_then_run_on_the_learners_program(tmp_path: Path) -> None:
    """The report must stay when a line is wrong: chapter 21, checked by a case of the learner's own (C083)."""
    client = _chapters(tmp_path, "P")
    url = "/api/plan/P9/gy-koteg"
    case = {"files": {"pontok.txt": "Rókák;30\nMedvék;sok\n", "rangsor.txt": "Rókák: 12\n"}}
    assert client.post(f"{url}/trial", json=case).status_code == 422  # nothing is said about the result
    said = "2. sor hibás: Medvék;sok\n1 hibás sor, a rangsor nem változott."
    good = client.post(f"{url}/trial", json={**case, "expected": said}).json()
    assert (good["verdict"], good["unsaid"]) == ("right", []) and 0 < good["catches"] <= good["mistakes"]
    wrote = client.post(f"{url}/trial", json={**case, "expected": said, "written": {"rangsor.txt": "Rókák: 30"}}).json()
    assert (wrote["verdict"], wrote["off"]) == ("wrong", ["rangsor.txt"])

    empties = 'open("rangsor.txt", "w").close()\nprint("2. sor hibás: Medvék;sok")\n'
    empties += 'raise SystemExit("1 hibás sor, a rangsor nem változott.")\n'
    (row,) = client.post(f"{url}/run", json={"code": empties, "trials": [{**case, "expected": said}]}).json()
    assert not row["passed"] and "Medvék;sok" in row["stdin"]
    assert row["actual"] == "rangsor.txt:\n(üres)" and row["expected"] == "rangsor.txt:\n(nem változik)"


def test_an_exercise_in_the_learners_own_folder(tmp_path: Path) -> None:
    c = _chapters(tmp_path, "D")

    place = tmp_path / "kassza"
    made = c.post("/api/folder/D1/gy-nemindul", json={"code": str(place)})
    assert made.status_code == 200
    assert (place / "README.md").is_file()
    again = c.post("/api/folder/D1/gy-nemindul", json={"code": str(place)})
    assert again.status_code == 422  # never over a full folder
    assert c.post("/api/folder/D1/gy-projekt", json={"code": str(tmp_path / "x")}).status_code == 404
    assert c.get("/api/chapters/D1/assets/start/kassza.py").status_code == 404

    wrong = c.post("/api/check/D1/gy-nemindul", json={"code": str(place)}).json()
    assert wrong["passed"] is False and "work" not in wrong
    (place / "kassza.py").write_text(
        'arak = [450, 690, 800]\nprint(f"Összesen: {sum(arak)} Ft")\n', encoding="utf-8", newline="\n"
    )
    assert c.post("/api/check/D1/gy-nemindul", json={"code": str(place)}).json()["passed"] is True
    assert c.post("/api/check/D1/gy-nemindul", json={"code": "kassza"}).status_code == 422
