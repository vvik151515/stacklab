"""The launchers run stacklab from any folder (uv only finds the project from inside it)."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import stacklab

ROOT = Path(__file__).resolve().parents[1]

windows_only = pytest.mark.skipif(
    sys.platform != "win32" or shutil.which("powershell") is None, reason="Windows launcher"
)


@windows_only
def test_ps1_launcher_works_outside_the_repository(tmp_path: Path) -> None:
    script = ROOT / "scripts" / "stacklab.ps1"
    result = subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script), "--version"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, result.stderr
    assert f"stacklab {stacklab.__version__}" in result.stdout


def test_cmd_launcher_names_the_project_folder() -> None:
    text = (ROOT / "StackLab.cmd").read_text(encoding="utf-8")
    assert '--project "%~dp0."' in text
    assert "stacklab.cli learn" in text


@pytest.mark.parametrize("launcher", ["StackLab.cmd", "scripts/stacklab.ps1"])
def test_launchers_do_not_lock_the_command(launcher: str) -> None:
    """A running stacklab.exe cannot be replaced on Windows, so an open app blocked `uv sync` (casebook C035)."""
    assert " python -m stacklab.cli " in (ROOT / launcher).read_text(encoding="utf-8")


def test_repo_root_outside_any_repository(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from stacklab.cli.common import repo_root

    monkeypatch.chdir(tmp_path)
    assert repo_root() == ROOT
