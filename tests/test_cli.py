"""The commands on a small course of their own: what they print, what they write, and their exit codes."""

from __future__ import annotations

import subprocess
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any

import pytest

from stacklab import __version__
from stacklab.cli import app, common, main
from stacklab.cli.repository import next_step
from stacklab.storage import copies
from stacklab.storage.profiles import Profiles

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def userdata(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Every command works on the real public course, and on an empty learner folder instead of the real one."""
    folder = tmp_path / "userdata"
    public = common.load_config(ROOT)
    packs = {k: v for k, v in public.pack_roots.items() if v.is_relative_to(ROOT)}
    config = replace(public, userdata=folder, devnotes=None, pack_roots=packs)
    monkeypatch.setattr(common, "load_config", lambda root: config)
    monkeypatch.chdir(ROOT)
    return folder


def run(capsys: pytest.CaptureFixture[str], *args: str) -> tuple[int, str]:
    code = main(list(args))
    return code, capsys.readouterr().out


# --- the entry points --------------------------------------------------------------


def test_the_package_and_the_module_start_the_same_command() -> None:
    for module in ("stacklab", "stacklab.cli"):
        out = subprocess.run([sys.executable, "-m", module, "--version"], capture_output=True, text=True, check=True)
        assert out.stdout.strip() == f"stacklab {__version__}"


@pytest.mark.parametrize("args", [[], ["nincs-ilyen"], ["registry", "torol"]])
def test_an_unknown_command_is_refused(args: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(args)
    assert exc.value.code == 2
    assert "usage: stacklab" in capsys.readouterr().err


# --- the course --------------------------------------------------------------------


def test_registry_check_and_gate(userdata: Path, capsys: pytest.CaptureFixture[str]) -> None:
    code, out = run(capsys, "registry", "check")
    assert code == 0 and out.startswith("registry: OK - ") and "private insert" not in out
    assert run(capsys, "registry", "gate", "--milestone", "v0.3")[1].startswith("gate v0.3: PASS")
    code, out = run(capsys, "registry", "gate", "--milestone", "v1.0", "--limit", "2")
    assert code == 1 and out.count("\n  - ") == 2 and "  … and " in out


def test_registry_report_says_when_it_is_out_of_date(
    userdata: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    (tmp_path / "content").mkdir()
    for name in ("registry.yaml", "syllabus.yaml", "competencies.yaml"):
        (tmp_path / "content" / name).write_bytes((ROOT / "content" / name).read_bytes())
    monkeypatch.setattr(common, "repo_root", lambda: tmp_path)
    assert run(capsys, "registry", "report", "--check")[0] == 1
    code, out = run(capsys, "registry", "report")
    assert code == 0 and "wrote" in out
    assert run(capsys, "registry", "report", "--check") == (0, "registry: report is up to date\n")


def test_content_commands(userdata: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(capsys, "content", "check", "P1") == (0, "content: 1 chapter(s) checked, 0 error(s), 0 warning(s)\n")
    assert run(capsys, "content", "check", "P1", "NINCS")[0] == 2
    code, out = run(capsys, "content", "ast", "P1")
    assert code == 0 and out.lstrip().startswith("{")
    assert run(capsys, "content", "ast", "P1", "P2")[0] == 2
    code, out = run(capsys, "content", "returns", "P1", "P2")
    assert code == 0 and "constructs" in out.splitlines()[-1]


def test_content_ref_hashes_a_symbol(userdata: Path, capsys: pytest.CaptureFixture[str]) -> None:
    code, out = run(capsys, "content", "ref", "--path", "engine/stacklab/cli/__init__.py", "--symbol", "main")
    assert code == 0 and "sha256=" in out
    assert run(capsys, "content", "ref", "--path", "engine/stacklab/cli/__init__.py", "--symbol", "nincs")[0] == 1


def test_qa_refuses_a_chapter_that_is_not_there(userdata: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(capsys, "qa", "run", "NINCS") == (2, "qa: unknown chapter NINCS\n")
    assert run(capsys, "qa", "run", "P19") == (2, "qa: chapter P19 has no folder yet\n")


def test_review_state_and_sheet(userdata: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(capsys, "review", "status", "P1")[1].startswith("P1: independent ")
    assert run(capsys, "review", "sheet", "P1", "--check") == (0, "review: 1 sheet(s) checked, all current\n")
    assert run(capsys, "review", "record", "P1")[0] == 2  # without a role and a verdict
    assert run(capsys, "review", "status", "NINCS")[0] == 2


def test_sources_and_situations(
    userdata: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    from stacklab.qa import sources

    def answer(outcome: str) -> Any:
        return lambda quotes: [{"claim": q["claim"], "url": q["url"], "outcome": outcome} for q in quotes]

    good, bad = next(iter(sources.GOOD)), next(o for o in sources.MEANING if o not in sources.GOOD)
    monkeypatch.setattr(sources, "check", answer(good))
    code, out = run(capsys, "sources", "check", "P1", "--no-write")
    assert code == 0 and out.endswith("sources: OK\n")
    monkeypatch.setattr(sources, "check", answer(bad))
    code, out = run(capsys, "sources", "check", "P1", "--no-write")
    assert code == 1 and sources.MEANING[bad] in out
    assert run(capsys, "sources", "check", "NINCS")[0] == 2
    code, out = run(capsys, "situations", "check", "--only", "P1", "--seeds", "1")
    assert code == 0 and "0 problem(s)" in out


# --- the learner's data ------------------------------------------------------------


def test_profile_and_backup(userdata: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(capsys, "backup", "create") == (
        1,
        "backup: még nincs profil; indítsd el az alkalmazást, és hozz létre egyet\n",
    )
    anna = Profiles(userdata).create("Anna")
    assert "Anna" in run(capsys, "profile", "list")[1]

    out_file = tmp_path / "anna.stacklab"
    assert run(capsys, "profile", "export", str(out_file))[0] == 0 and out_file.stat().st_size > 0
    assert run(capsys, "profile", "export", str(out_file)) == (1, f"profile: már létezik: {out_file}\n")
    assert run(capsys, "profile", "import")[0] == 2
    assert "a neve Béla" in run(capsys, "profile", "import", str(out_file), "--profile", "Béla")[1]
    assert run(capsys, "backup", "list")[1].startswith("backup: több profil is van")
    assert run(capsys, "backup", "create", "--profile", "Cili") == (1, "backup: nincs Cili nevű profil\n")

    assert run(capsys, "backup", "create", "--profile", anna["id"])[0] == 0
    listed = run(capsys, "backup", "list", "--profile", "Anna")[1]
    assert "1 mentés" in listed and "0 esemény" in listed
    assert run(capsys, "backup", "restore", "--profile", "Anna")[0] == 2
    assert run(capsys, "backup", "restore", listed.split()[0], "--profile", "Anna")[1].startswith(
        "backup: visszaállítva"
    )


def test_docs_status_without_a_download(userdata: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(capsys, "docs", "status") == (0, "docs: nincs letöltve\n")


# --- the copies of the program -----------------------------------------------------


def test_lab_asks_for_a_name_and_a_confirmation(userdata: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(capsys, "lab", "list") == (0, "lab: 0 gyakorlómásolat\n")
    assert run(capsys, "lab", "create")[0] == 2
    code, out = run(capsys, "lab", "remove", "proba")
    assert code == 2 and "--yes" in out
    code, out = run(capsys, "lab", "diff", "proba")
    assert code == 1 and out.startswith("lab: ")


def test_stable_does_not_update_under_a_running_app(
    userdata: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    assert run(capsys, "stable", "status")[1].startswith("stable: telepítve: nincs")
    monkeypatch.setattr(copies, "is_running", lambda: True)
    monkeypatch.setattr(copies, "pending_release", lambda cfg, root: "v9.9.9")
    code, out = run(capsys, "stable", "update")
    assert code == 1 and "előbb zárd be az ablakát" in out


def test_learn_opens_the_running_app_instead_of_a_second_one(
    userdata: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    opened: list[str] = []
    monkeypatch.setattr(copies, "is_running", lambda: True)
    monkeypatch.setattr(copies, "pending_release", lambda cfg, root: "v9.9.9")
    monkeypatch.setattr(app.webbrowser, "open", opened.append)
    code, out = run(capsys, "learn")
    assert code == 0 and "v9.9.9" in out and opened == ["http://127.0.0.1:8765/"]


def test_learn_starts_the_old_version_when_the_update_fails(
    userdata: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def fail(cfg: Any, root: Path) -> None:
        raise copies.CopyError("nincs hálózat")

    monkeypatch.setattr(copies, "is_running", lambda: False)
    monkeypatch.setattr(copies, "pending_release", lambda cfg, root: "v9.9.9")
    monkeypatch.setattr(copies, "update_stable", fail)
    monkeypatch.setattr(copies, "learn_command", lambda cfg, root: ([sys.executable, "-c", ""], root, "test copy"))
    code, out = run(capsys, "learn")
    assert code == 0 and "nincs hálózat" in out and out.endswith("innen indul: test copy\n")


def test_serve_needs_the_built_page(
    userdata: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(common, "repo_root", lambda: tmp_path)
    code, out = run(capsys, "serve")
    assert code == 2 and "még nincs kész" in out


# --- the repository ----------------------------------------------------------------


def test_status_and_the_guards(userdata: Path, capsys: pytest.CaptureFixture[str]) -> None:
    code, out = run(capsys, "status")
    assert code == 0 and "docs/project/roadmap.md" in out and "curriculum: " in out
    assert run(capsys, "no-stub")[0] == 0


def test_next_step_reads_private_handover(tmp_path: Path) -> None:
    (tmp_path / "HANDOVER.md").write_text(
        "# H\n\n## Következő lépés\n\n1. Write the AST.\n\n## Other\n\nignored\n", encoding="utf-8"
    )
    out = next_step(tmp_path)
    assert "1. Write the AST." in out
    assert "ignored" not in out


def test_next_step_without_notes_points_to_roadmap(tmp_path: Path) -> None:
    assert "docs/project/roadmap.md" in next_step(None)
    assert "docs/project/roadmap.md" in next_step(tmp_path)  # folder without HANDOVER.md


def test_next_step_without_section(tmp_path: Path) -> None:
    (tmp_path / "HANDOVER.md").write_text("# H\n", encoding="utf-8")
    assert "no '## Következő lépés' section" in next_step(tmp_path)
