"""Planted private material must be caught; ordinary content must pass.

Forbidden strings are assembled at runtime so this test file does not trip
the scanner itself.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from stacklab.privacy import scan

DRIVE = "Z" + ":" + "\\"
AT = "@"


def ids(findings: list[scan.Finding]) -> set[str]:
    return {f.rule_id for f in findings if not f.suppressed}


def scan_one(text: str, rel: str = "docs/x.md") -> set[str]:
    return ids(list(scan.scan_blob(rel, text.encode(), scan.GENERIC_RULES)))


@pytest.mark.parametrize(
    ("text", "rule"),
    [
        (f"see {DRIVE}secret{chr(92)}notes.txt", "abs-windows-path"),
        ("path " + "Z" + ":/data/x", "abs-windows-path"),
        ("/home/" + "alice/.ssh", "abs-user-home"),
        ("token ghp_" + "a" * 36, "github-token"),
        ("github_pat_" + "B" * 40, "github-token"),
        ("AKIA" + "ABCDEFGHIJKLMNOP", "aws-access-key"),
        ("key sk-" + "x" * 30, "openai-style-key"),
        ("-----BEGIN " + "RSA PRIVATE KEY-----", "private-key"),
        ("api_key = '" + "q" * 20 + "'", "generic-secret-assignment"),
        ('{"body_' + 'sha256": "ab", "messages": []}', "raw-model-call"),
        ("contact jane.doe" + AT + "gmail.com", "email-address"),
    ],
)
def test_planted_material_is_detected(text: str, rule: str) -> None:
    assert rule in scan_one(text)


@pytest.mark.parametrize(
    "text",
    [
        "A plain sentence with https://docs.python.org/3/ and a ratio 3:1.",
        "Commit as 123+someone" + AT + "users.noreply.github.com",
        "Co-Authored-By: Jane Roe <2+jane" + AT + "users.noreply.github.com>",
        "GitHub <noreply" + AT + "github.com> merged the pull request",
        "release notes: contact support" + AT + "github.com",
        "dependabot <49699333+dependabot[bot]" + AT + "users.noreply.github.com>",
        "user" + AT + "example.com is a documentation address",
        "Relative path content/registry.yaml and engine/stacklab/cli.py",
        "Time 12:30 and a dict {'a': 1}",
    ],
)
def test_ordinary_content_passes(text: str) -> None:
    assert scan_one(text) == set()


def test_inline_suppression_is_reported_but_not_blocking() -> None:
    line = f"example {DRIVE}x  privacy-scan: allow abs-windows-path -- documented example"
    findings = list(scan.scan_text(line, "docs/a.md", scan.GENERIC_RULES))
    assert findings and all(f.suppressed for f in findings)


def test_suppression_needs_a_reason() -> None:
    line = f"example {DRIVE}x  privacy-scan: allow abs-windows-path"
    assert "abs-windows-path" in ids(list(scan.scan_text(line, "docs/a.md", scan.GENERIC_RULES)))


@pytest.mark.parametrize(
    ("rel", "rule"),
    [
        ("docs/agent.sqlite", "forbidden-file"),
        ("tests/data/calls.jsonl", "forbidden-file"),
        ("engine/.env", "forbidden-file"),
        ("docs/adr.zip", "archive"),
        ("random_dir/file.txt", "top-level-not-allowed"),
        ("private/notes.md", "top-level-not-allowed"),
        ("userdata/progress.md", "top-level-not-allowed"),
    ],
)
def test_forbidden_paths(rel: str, rule: str) -> None:
    assert rule in ids(list(scan.scan_path_name(rel)))


def test_sqlite_content_detected_even_with_innocent_name() -> None:
    data = b"SQLite format 3\x00" + b"\x00" * 100
    assert "forbidden-file" in ids(list(scan.scan_blob("docs/image.png", data, scan.GENERIC_RULES)))


def test_large_file_detected() -> None:
    data = b"a" * (scan.MAX_FILE_BYTES + 1)
    assert "file-too-large" in ids(list(scan.scan_blob("docs/big.txt", data, scan.GENERIC_RULES)))


def test_local_rules_loaded_from_outside_repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    local = tmp_path / "privacy.local.json"
    local.write_text(json.dumps({"rules": [{"id": "codename", "pattern": "ProjectZebra"}]}), encoding="utf-8")
    monkeypatch.setenv("STACKLAB_PRIVACY_LOCAL", str(local))
    rules = scan.load_local_rules(tmp_path / "repo")
    found = ids(list(scan.scan_text("uses ProjectZebra internals", "docs/a.md", rules)))
    assert found == {"local:codename"}


def test_tree_scoped_local_rule_is_skipped_in_history(
    repo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    local = tmp_path / "privacy.local.json"
    rule = {"id": "acct", "pattern": "zebra42", "scope": "tree"}
    local.write_text(json.dumps({"rules": [rule]}), encoding="utf-8")
    monkeypatch.setenv("STACKLAB_PRIVACY_LOCAL", str(local))
    (repo / "docs").mkdir()
    (repo / "docs" / "a.md").write_text("old text by zebra42\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "docs: a")
    assert scan.main(["--history", "--repo-root", str(repo)]) == 0
    assert scan.main(["--repo-root", str(repo)]) == 1  # the current tree still has it
    assert "local:acct" in capsys.readouterr().out


def test_unknown_rule_scope_is_rejected(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    local = tmp_path / "privacy.local.json"
    local.write_text(json.dumps({"rules": [{"id": "x", "pattern": "x", "scope": "past"}]}), encoding="utf-8")
    monkeypatch.setenv("STACKLAB_PRIVACY_LOCAL", str(local))
    with pytest.raises(ValueError, match="scope"):
        scan.load_local_rules(tmp_path)


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    r = tmp_path / "r"
    r.mkdir()
    _git(r, "init", "-q", "-b", "main")
    _git(r, "config", "user.name", "Test")
    _git(r, "config", "user.email", "1+test" + AT + "users.noreply.github.com")
    _git(r, "config", "commit.gpgsign", "false")
    return r


def test_staged_scan_catches_planted_secret(repo: Path) -> None:
    (repo / "docs").mkdir()
    (repo / "docs" / "a.md").write_text("ok\ntoken ghp_" + "z" * 36 + "\n", encoding="utf-8")
    _git(repo, "add", ".")
    findings = scan.scan_entries(scan.staged_entries(repo), list(scan.GENERIC_RULES))
    assert "github-token" in ids(findings)


def test_history_scan_finds_material_removed_later(repo: Path) -> None:
    (repo / "docs").mkdir()
    f = repo / "docs" / "a.md"
    f.write_text(f"oops {DRIVE}leak\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "add")
    f.write_text("clean\n", encoding="utf-8")
    _git(repo, "commit", "-q", "-am", "clean")
    assert ids(scan.scan_entries(scan.tracked_entries(repo), list(scan.GENERIC_RULES))) == set()
    assert "abs-windows-path" in ids(scan.scan_entries(scan.history_entries(repo), list(scan.GENERIC_RULES)))


def test_history_scan_checks_commit_messages_and_authors(repo: Path) -> None:
    (repo / "docs").mkdir()
    (repo / "docs" / "a.md").write_text("clean\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "mention someone" + AT + "gmail.com")
    assert "email-address" in ids(scan.scan_entries(scan.history_entries(repo), list(scan.GENERIC_RULES)))


def test_history_entries_are_exact(repo: Path) -> None:
    """Empty, binary and awkward files, and every commit, come out of the one git process unchanged."""
    contents = {
        "a.txt": b"",
        "b.bin": bytes(range(256)) * 3,
        "c.txt": b"no newline at end",
        "docs/d e.md": b"x blob 5\n\n\n",
    }
    (repo / "docs").mkdir()
    for name, data in contents.items():
        (repo / name).write_bytes(data)
    _git(repo, "-c", "core.autocrlf=false", "add", ".")
    _git(repo, "commit", "-q", "-m", "first\n\nbody line")
    _git(repo, "commit", "-q", "--allow-empty", "-m", "second")
    entries = list(scan.history_entries(repo))
    assert {n: d for n, d in entries if not n.startswith("commit ")} == contents
    messages = [d.decode() for n, d in entries if n.startswith("commit ")]
    assert len(messages) == 2 and messages[0].rstrip().endswith("second") and "body line" in messages[1]


def test_history_scan_on_empty_repo_is_clean(repo: Path) -> None:
    assert scan.scan_entries(scan.history_entries(repo), list(scan.GENERIC_RULES)) == []


CLAUDE = "Cla" + "ude"


@pytest.mark.parametrize(
    "line",
    [
        "Co-Authored-By: " + CLAUDE + " Opus <noreply" + AT + "anthropic.com>",
        "co-authored-by: " + CLAUDE + " <x" + AT + "example.com>",
        "🤖 Generated with [" + CLAUDE + " Code](https://claude" + ".com/claude-code)",
        "https://claude.ai/code/" + "session_abc123",
    ],
)
def test_ai_attribution_is_rejected(line: str) -> None:
    assert "ai-attribution" in ids(list(scan.scan_text(line, "msg", scan.GENERIC_RULES)))


@pytest.mark.parametrize(
    "line",
    [
        "Co-Authored-By: Jane Roe <1+jane" + AT + "users.noreply.github.com>",
        "The policy forbids `Co-Authored-By: " + CLAUDE + "` trailers.",  # mentioned in prose, not a trailer
        "fix(registry): reject prerequisites planned later",
    ],
)
def test_normal_messages_pass_attribution_rule(line: str) -> None:
    assert "ai-attribution" not in ids(list(scan.scan_text(line, "msg", scan.GENERIC_RULES)))


def test_message_file_mode(tmp_path: Path) -> None:
    good = tmp_path / "good.txt"
    good.write_text("feat(m02): add step tracer\n", encoding="utf-8")
    bad = tmp_path / "bad.txt"
    bad.write_text("feat: x\n\nCo-Authored-By: " + CLAUDE + " <noreply" + AT + "anthropic.com>\n", encoding="utf-8")
    assert scan.main(["--message-file", str(good), "--repo-root", str(tmp_path), "--no-local-rules"]) == 0
    assert scan.main(["--message-file", str(bad), "--repo-root", str(tmp_path), "--no-local-rules"]) == 1


def test_commit_msg_hook_blocks_attribution(repo: Path) -> None:
    hooks = Path(__file__).resolve().parents[2] / "scripts" / "hooks"
    target = repo / "scripts" / "hooks"
    target.mkdir(parents=True)
    for name in ("commit-msg", "_python.sh"):
        (target / name).write_bytes((hooks / name).read_bytes())
    _git(repo, "config", "core.hooksPath", "scripts/hooks")
    # The hook finds the engine under the repo root; point it at this checkout's engine instead.
    engine = (Path(__file__).resolve().parents[2] / "engine").as_posix()
    hook = target / "commit-msg"
    hook.write_text(hook.read_text(encoding="utf-8").replace('"$ROOT/engine"', f'"{engine}"'), encoding="utf-8")
    (repo / "docs").mkdir()
    (repo / "docs" / "a.md").write_text("x\n", encoding="utf-8")
    _git(repo, "add", "docs")
    bad = subprocess.run(
        ["git", "commit", "-q", "-m", "docs: x\n\nCo-Authored-By: " + CLAUDE + " <noreply" + AT + "anthropic.com>"],
        cwd=repo,
        capture_output=True,
        check=False,
    )
    assert bad.returncode != 0
    ok = subprocess.run(["git", "commit", "-q", "-m", "docs: add a"], cwd=repo, capture_output=True, check=False)
    assert ok.returncode == 0, ok.stderr


def test_history_scan_ignores_layout_of_removed_files(repo: Path) -> None:
    (repo / "notes.md").write_text("old top-level file\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "add notes")
    _git(repo, "rm", "-q", "notes.md")
    _git(repo, "commit", "-q", "-m", "remove notes")
    history = scan.scan_entries(scan.history_entries(repo), list(scan.GENERIC_RULES), check_layout=False)
    assert "top-level-not-allowed" not in ids(history)


def test_history_scan_still_finds_forbidden_files(repo: Path) -> None:
    (repo / "docs").mkdir()
    (repo / "docs" / "agent.sqlite").write_bytes(b"SQLite format 3\x00")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "oops")
    history = scan.scan_entries(scan.history_entries(repo), list(scan.GENERIC_RULES), check_layout=False)
    assert "forbidden-file" in ids(history)
