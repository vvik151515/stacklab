"""Curriculum registry: validation, computed completion and milestone gates."""

from __future__ import annotations

import dataclasses
import json
from pathlib import Path

import pytest
import yaml

from stacklab import registry
from stacklab.config import load_config
from stacklab.qa import curriculum
from stacklab.registry import State

REPO = Path(__file__).resolve().parents[1]


def write_registry(
    root: Path,
    chapters: list[dict[str, object]],
    dims: list[dict[str, str]] | None = None,
    extra: dict[str, object] | None = None,
) -> Path:
    content = root / "content"
    content.mkdir(parents=True, exist_ok=True)
    (content / "competencies.yaml").write_text(
        yaml.safe_dump({"schema": 1, "competencies": {"python": {"hu": "x", "en": "x"}}}), encoding="utf-8"
    )
    data = {
        "schema": 1,
        "dimensions": dims
        or [
            {"id": "theory", "hu": "Elmélet", "en": "Theory", "required_from": "v0.2"},
            {"id": "ladder", "hu": "Gy", "en": "Ladder", "required_from": "v0.3"},
            {"id": "slides", "hu": "Dia", "en": "Slides", "required_from": "v0.4"},
        ],
        "packs": {"P": {"hu": "P", "en": "P", "visibility": "public"}},
        "chapters": chapters,
        **(extra or {}),
    }
    (content / "registry.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    return content


def ch(cid: str, target: str = "v0.3", prereq: list[str] | None = None) -> dict[str, object]:
    return {
        "id": cid,
        "pack": "P",
        "target": target,
        "hu": "cím",
        "en": "title",
        "prerequisites": prereq or [],
        "competencies": ["python"],
    }


# --- the real registry ----------------------------------------------------------


def test_real_registry_is_valid() -> None:
    reg = registry.load(REPO / "content")
    assert [p.message for p in registry.validate(reg)] == []


def test_every_topic_of_the_first_plan_is_still_here() -> None:
    """Splitting a chapter must not lose its topic (ADR 0028). Pack U moved to the private pack's own registry."""
    reg = registry.load(REPO / "content")
    first_plan = (
        {f"P{i}" for i in range(1, 20)}  # P split for beginners (ADR 0012)
        | {f"A{i}" for i in range(1, 14)}
        | {f"O{i}" for i in range(1, 16)}
        | {f"E{i}" for i in range(1, 7)}
        | {f"T{i}" for i in range(1, 16)}  # T11-T15 added by ADR 0007
        | {f"I{i}" for i in range(1, 6)}
        | {f"F{i}" for i in range(1, 8)}  # F, W, S, X added by ADR 0010 review
        | {f"W{i}" for i in range(1, 5)}
        | {f"S{i}" for i in range(1, 6)}
        | {f"X{i}" for i in range(1, 6)}
    )
    assert first_plan <= {c.origin or c.id for c in reg.chapters}
    assert {c.origin for c in reg.chapters if c.origin} <= first_plan


def test_first_learning_release_scope() -> None:
    reg = registry.load(REPO / "content")
    assert {c.id for c in reg.chapters if c.target == "v0.3"} == {"P1", "P2", "P3", "P4"}


def test_real_path_starts_from_zero() -> None:
    reg = registry.load(REPO / "content")
    assert reg.path[:4] == ["P1", "P2", "P3", "P4"]
    assert reg.chapter("P1").prerequisites == ()
    assert reg.number("P1") == 1
    assert len(reg.path) == len(reg.chapters)


def test_generated_report_is_up_to_date() -> None:
    reg = registry.load(REPO / "content")
    roots = load_config(REPO).pack_roots
    current = (REPO / "docs" / "project" / "curriculum-status.md").read_text(encoding="utf-8")
    assert current == curriculum.render(reg, registry.compute(reg, roots), roots), "run `stacklab registry report`"


# --- validation -----------------------------------------------------------------


def problems(tmp_path: Path, chapters: list[dict[str, object]]) -> list[str]:
    return [p.message for p in registry.validate(registry.load(write_registry(tmp_path, chapters)))]


def test_cycle_detected(tmp_path: Path) -> None:
    msgs = problems(tmp_path, [ch("P1", prereq=["P2"]), ch("P2", prereq=["P1"])])
    assert any("cycle" in m for m in msgs)


def test_unknown_prerequisite_detected(tmp_path: Path) -> None:
    assert any("unknown prerequisite" in m for m in problems(tmp_path, [ch("P1", prereq=["P9"])]))


def test_prerequisite_planned_later_detected(tmp_path: Path) -> None:
    msgs = problems(tmp_path, [ch("P1", "v0.5"), ch("P2", "v0.3", ["P1"])])
    assert any("planned later" in m for m in msgs)


def test_duplicate_id_detected(tmp_path: Path) -> None:
    assert any("duplicate chapter" in m for m in problems(tmp_path, [ch("P1"), ch("P1")]))


def test_unknown_competency_detected(tmp_path: Path) -> None:
    bad = ch("P1")
    bad["competencies"] = ["telepathy"]
    assert any("unknown competency" in m for m in problems(tmp_path, [bad]))


def test_bad_milestone_detected(tmp_path: Path) -> None:
    assert any("invalid milestone" in m for m in problems(tmp_path, [ch("P1", "soon")]))


def test_milestone_ordering_is_numeric() -> None:
    assert registry.milestone_key("v0.10") > registry.milestone_key("v0.9")
    assert registry.milestone_key("v1.0") > registry.milestone_key("v0.11")


# --- computed completion --------------------------------------------------------


def setup_chapter(tmp_path: Path) -> tuple[registry.Registry, dict[str, Path], Path]:
    reg = registry.load(write_registry(tmp_path, [ch("P1", "v0.3"), ch("P2", "v0.4", ["P1"])]))
    packs = tmp_path / "packs" / "P"
    chapter = packs / "P1"
    chapter.mkdir(parents=True)
    (chapter / "chapter.md").write_text("# P1\n", encoding="utf-8")
    return reg, {"P": packs}, chapter


def record(chapter: Path, states: dict[str, str], content_hash: str | None = None) -> None:
    h = content_hash or registry.content_hash(chapter)
    (chapter / "qa").mkdir(exist_ok=True)
    payload = {"dimensions": {d: {"state": s, "content_hash": h} for d, s in states.items()}}
    (chapter / "qa" / "status.json").write_text(json.dumps(payload), encoding="utf-8")


def states_of(reg: registry.Registry, roots: dict[str, Path], cid: str, level: str) -> dict[str, State]:
    return next(s for s in registry.compute(reg, roots, level) if s.chapter.id == cid).states


def test_future_dimensions_are_not_available(tmp_path: Path) -> None:
    reg, roots, _ = setup_chapter(tmp_path)
    s = states_of(reg, roots, "P1", "v0.3")
    assert s["slides"] is State.NOT_AVAILABLE
    assert s["theory"] is State.IN_PROGRESS


def test_chapter_without_directory_is_planned(tmp_path: Path) -> None:
    reg, roots, _ = setup_chapter(tmp_path)
    assert states_of(reg, roots, "P2", "v0.3")["theory"] is State.PLANNED


def test_recorded_done_is_trusted_only_for_unchanged_content(tmp_path: Path) -> None:
    reg, roots, chapter = setup_chapter(tmp_path)
    record(chapter, {"theory": "done", "ladder": "done"})
    assert states_of(reg, roots, "P1", "v0.3")["theory"] is State.DONE
    (chapter / "chapter.md").write_text("# P1 changed\n", encoding="utf-8")
    assert states_of(reg, roots, "P1", "v0.3")["theory"] is State.STALE


def test_qa_output_does_not_affect_content_hash(tmp_path: Path) -> None:
    _, _, chapter = setup_chapter(tmp_path)
    before = registry.content_hash(chapter)
    record(chapter, {"theory": "done"})
    assert registry.content_hash(chapter) == before


def test_hand_written_state_cannot_claim_unknown_value(tmp_path: Path) -> None:
    reg, roots, chapter = setup_chapter(tmp_path)
    record(chapter, {"theory": "verified-by-me"})
    assert states_of(reg, roots, "P1", "v0.3")["theory"] is State.IN_PROGRESS


# --- gates ----------------------------------------------------------------------


def test_gate_ignores_dimensions_that_arrive_later(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(registry, "FEATURE_LEVEL", "v0.3")
    reg, roots, chapter = setup_chapter(tmp_path)
    record(chapter, {"theory": "done", "ladder": "done"})
    result = registry.gate(reg, registry.compute(reg, roots, "v0.3"), "v0.3")
    assert result.ok, result.missing  # slides (v0.4) and P2 (target v0.4) are not required yet


def test_gate_fails_when_required_dimension_missing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(registry, "FEATURE_LEVEL", "v0.3")
    reg, roots, chapter = setup_chapter(tmp_path)
    record(chapter, {"theory": "done"})
    result = registry.gate(reg, registry.compute(reg, roots, "v0.3"), "v0.3")
    assert not result.ok
    assert any("P1/ladder" in m for m in result.missing)


def test_later_gate_requires_backfill_of_new_dimension(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(registry, "FEATURE_LEVEL", "v0.4")
    reg, roots, chapter = setup_chapter(tmp_path)
    record(chapter, {"theory": "done", "ladder": "done"})
    result = registry.gate(reg, registry.compute(reg, roots, "v0.4"), "v0.4")
    assert any("P1/slides" in m for m in result.missing)


def test_v1_gate_requires_everything(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(registry, "FEATURE_LEVEL", "v1.0")
    reg, roots, chapter = setup_chapter(tmp_path)
    record(chapter, {"theory": "done", "ladder": "done", "slides": "done"})
    result = registry.gate(reg, registry.compute(reg, roots, "v1.0"), "v1.0")
    assert not result.ok
    assert all(m.startswith("P2/") for m in result.missing)


def test_gate_reports_unimplemented_features_as_missing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # At feature level v0.1, a v0.3 gate cannot pass: its features do not exist yet. The gate judges at the
    # level the statuses were computed at, not at the engine's own level.
    monkeypatch.setattr(registry, "FEATURE_LEVEL", "v1.0")
    reg, roots, _ = setup_chapter(tmp_path)
    result = registry.gate(reg, registry.compute(reg, roots, "v0.1"), "v0.3")
    assert not result.ok
    assert any("not implemented yet" in m for m in result.missing)


# --- config privacy ---------------------------------------------------------------


def test_private_pack_inside_repo_is_rejected(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    (repo / "content").mkdir(parents=True)
    cfg = tmp_path / "config.local.toml"
    cfg.write_text('[packs]\nU = "repo/content/private"\n', encoding="utf-8")
    monkeypatch.setenv("STACKLAB_CONFIG", str(cfg))
    with pytest.raises(ValueError, match="inside the repository"):
        load_config(repo)


def test_private_pack_outside_repo_is_used(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    (repo / "content").mkdir(parents=True)
    cfg = tmp_path / "config.local.toml"
    cfg.write_text('[packs]\nU = "private/U"\n[paths]\nuserdata = "userdata"\n', encoding="utf-8")
    monkeypatch.setenv("STACKLAB_CONFIG", str(cfg))
    loaded = load_config(repo)
    assert loaded.pack_roots["U"] == (tmp_path / "private" / "U").resolve()
    assert loaded.userdata == (tmp_path / "userdata").resolve()


def test_devnotes_inside_repo_is_rejected(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    (repo / "content").mkdir(parents=True)
    cfg = tmp_path / "config.local.toml"
    cfg.write_text('[paths]\ndevnotes = "repo/docs/dev"\n', encoding="utf-8")
    monkeypatch.setenv("STACKLAB_CONFIG", str(cfg))
    with pytest.raises(ValueError, match="devnotes"):
        load_config(repo)


def _reg_with(**changes: object) -> registry.Registry:
    reg = registry.load(REPO / "content")
    p17 = reg.chapter("P17b")
    reg.chapters[reg.chapters.index(p17)] = dataclasses.replace(p17, **changes)  # type: ignore[arg-type]
    return reg


def test_real_registry_has_case_links() -> None:
    reg = registry.load(REPO / "content")
    assert reg.chapter("P17b").cases == ("T5",)


def test_unknown_case_is_rejected() -> None:
    msgs = [p.message for p in registry.validate(_reg_with(cases=("T99",)))]
    assert "P17b: unknown case chapter T99" in msgs


def test_case_outside_case_study_pack_is_rejected() -> None:
    msgs = [p.message for p in registry.validate(_reg_with(cases=("P6",)))]
    assert "P17b: case P6 is not in a case-study pack" in msgs


def test_case_listing_itself_is_rejected() -> None:
    msgs = [p.message for p in registry.validate(_reg_with(cases=("P17b",)))]
    assert "P17b: lists itself as a case" in msgs


# --- learning path and threads (ADR 0012) ---------------------------------------


def path_problems(tmp_path: Path, chapters: list[dict[str, object]], extra: dict[str, object]) -> list[str]:
    return [p.message for p in registry.validate(registry.load(write_registry(tmp_path, chapters, extra=extra)))]


def stages(*groups: list[str]) -> dict[str, object]:
    return {"stages": [{"id": f"s{i}", "hu": "s", "en": "s", "chapters": g} for i, g in enumerate(groups)]}


def test_number_is_the_position_in_the_path(tmp_path: Path) -> None:
    chapters = [ch("P2"), ch("P1", prereq=["P2"]), ch("P3", prereq=["P1"])]
    reg = registry.load(write_registry(tmp_path, chapters, extra=stages(["P2"], ["P1", "P3"])))
    assert [p.message for p in registry.validate(reg)] == []
    assert [reg.number(c) for c in ("P2", "P1", "P3")] == [1, 2, 3]
    assert reg.stage_of("P3") is not None and reg.stage_of("P3").id == "s1"
    assert reg.ancestors("P3") == {"P1", "P2"}


def test_prerequisite_later_in_the_path_is_an_error(tmp_path: Path) -> None:
    msgs = path_problems(tmp_path, [ch("P1", prereq=["P2"]), ch("P2")], stages(["P1", "P2"]))
    assert any("depends on P2, which comes later in the path" in m for m in msgs)


def test_every_chapter_must_be_in_the_path(tmp_path: Path) -> None:
    msgs = path_problems(tmp_path, [ch("P1"), ch("P2")], stages(["P1"]))
    assert "P2: not in the learning path (stages)" in msgs


def test_chapter_twice_in_the_path(tmp_path: Path) -> None:
    msgs = path_problems(tmp_path, [ch("P1")], stages(["P1"], ["P1"]))
    assert "P1 appears more than once in the learning path" in msgs


def test_thread_must_follow_the_path(tmp_path: Path) -> None:
    extra = {**stages(["P1", "P2"]), "threads": [{"id": "t", "hu": "t", "en": "t", "chapters": ["P2", "P1"]}]}
    msgs = path_problems(tmp_path, [ch("P1"), ch("P2")], extra)
    assert "thread t: chapters are not in learning-path order" in msgs
    reg = registry.load(write_registry(tmp_path, [ch("P1"), ch("P2")], extra=extra))
    found = reg.thread_of("P1")
    assert found is not None and found[1] == "P2"


def test_a_chapter_grows_one_program(tmp_path: Path) -> None:
    threads = [
        {"id": "a", "hu": "a", "en": "a", "chapters": ["P1", "P2"]},
        {"id": "b", "hu": "b", "en": "b", "chapters": ["P2"], "form": "video"},
    ]
    msgs = path_problems(tmp_path, [ch("P1"), ch("P2")], {**stages(["P1", "P2"]), "threads": threads})
    assert "P2: belongs to more than one thread" in msgs
    assert "thread b: form must be one of python, files" in msgs


def test_a_stage_closes_with_its_last_python_program(tmp_path: Path) -> None:
    threads = [
        {"id": "a", "hu": "a", "en": "a", "chapters": ["P1"]},
        {"id": "b", "hu": "b", "en": "b", "chapters": ["P2"], "form": "files"},
    ]
    reg = registry.load(
        write_registry(tmp_path, [ch("P1"), ch("P2")], extra={**stages(["P1", "P2"]), "threads": threads})
    )
    closed = reg.closes_stage("P1")
    assert closed is not None and "P1" in closed.chapters
    assert reg.closes_stage("P2") is None


# --- private packs and the shorter route (ADR 0028) -------------------------------


def private_pack(root: Path, chapters: list[dict[str, object]], **extra: object) -> dict[str, Path]:
    folder = root / "private"
    folder.mkdir(exist_ok=True)
    pack = {"id": "U", "hu": "Eset", "en": "Case", "visibility": "private", "case_study": True}
    data = {"schema": 1, "pack": pack, "chapters": chapters, **extra}
    (folder / "registry.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    return {"U": folder}


def insert(cid: str, after: str, prereq: list[str], twins: list[str]) -> dict[str, object]:
    out = {k: v for k, v in ch(cid, prereq=prereq).items() if k != "pack"}
    return {**out, "after": after, "twins": twins}


def test_an_insert_has_a_place_but_no_number(tmp_path: Path) -> None:
    content = write_registry(tmp_path, [ch("P1"), ch("P2"), ch("P3")], extra=stages(["P1", "P2"], ["P3"]))
    roots = private_pack(
        tmp_path,
        [insert("U1", "P1", ["P1"], ["P2"]), insert("U2", "U1", ["U1"], ["P2"])],
        introduces={"U1": ["with"]},
    )
    public, merged = registry.load(content), registry.load(content, roots)
    assert [p.message for p in registry.validate(merged)] == []
    assert public.path == ["P1", "P2", "P3"] and merged.path == ["P1", "U1", "U2", "P2", "P3"]
    assert [public.number(c) for c in public.path] == [merged.number(c) for c in public.path] == [1, 2, 3]
    assert merged.number("U1") is None and merged.packs["U"]["visibility"] == "private"
    assert merged.introduces == {"U1": ("with",)} and public.introduces == {}


def test_a_public_chapter_must_not_need_a_private_one(tmp_path: Path) -> None:
    content = write_registry(tmp_path, [ch("P1"), ch("P2", prereq=["U1"])], extra=stages(["P1", "P2"]))
    roots = private_pack(tmp_path, [insert("U1", "P1", ["P1"], [])])
    assert "P2: unknown prerequisite U1" in [p.message for p in registry.validate(registry.load(content))]
    msgs = [p.message for p in registry.validate(registry.load(content, roots))]
    assert "P2: a public chapter must not need U1, which is in a private pack" in msgs
    assert any(m.startswith("U1: a private chapter needs twins") for m in msgs)


def test_the_route_holds_the_goals_and_all_they_need(tmp_path: Path) -> None:
    chapters = [ch("P1"), ch("P2"), ch("P3", prereq=["P1"]), ch("P4", prereq=["P3"])]
    route = [
        {"id": "one", "hu": "a", "en": "a", "goal": "g", "goals": ["P3"]},
        {"id": "two", "hu": "b", "en": "b", "goal": "g", "goals": ["P4"]},
    ]
    extra = {**stages(["P1", "P2", "P3", "P4"]), "route": route}
    reg = registry.load(write_registry(tmp_path, chapters, extra=extra))
    assert reg.stations() == {"P1": "one", "P3": "one", "P4": "two"}


def test_the_real_route_contains_every_independent_trial() -> None:
    """Learning on one's own is a goal of the course, so the shorter route keeps all five trials."""
    reg = registry.load(REPO / "content")
    station = reg.stations()
    assert [station.get(f"N{i}") for i in range(1, 6)] == [
        "automation", "service", "service", "own-features", "independent"
    ]  # fmt: skip
    assert all(s.goal and set(s.outcomes) == set(registry.OUTCOMES) and s.project for s in reg.stages)


def test_a_stage_with_a_project_closes_there(tmp_path: Path) -> None:
    data = {"stages": [{"id": "s", "hu": "s", "en": "s", "chapters": ["P1", "P2"], "project": "P2"}]}
    reg = registry.load(write_registry(tmp_path, [ch("P1"), ch("P2")], extra=data))
    assert reg.closes_stage("P1") is None and reg.closes_stage("P2") is not None


def test_content_hash_ignores_line_endings(tmp_path: Path) -> None:
    # git stores LF; a Windows working copy may hold CRLF. Both are the same content.
    a, b = tmp_path / "a", tmp_path / "b"
    for d, nl in ((a, b"\n"), (b, b"\r\n")):
        d.mkdir()
        (d / "chapter.md").write_bytes(b"# P1" + nl + b"text" + nl)
        (d / "fig.png").write_bytes(b"\x89PNG\r\n\x1a\n")
    assert registry.content_hash(a) == registry.content_hash(b)
    (b / "fig.png").write_bytes(b"\x89PNG\n\x1a\n")
    assert registry.content_hash(a) != registry.content_hash(b)
