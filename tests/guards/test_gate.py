"""The local gate really runs its steps (scripts/check.ps1)."""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
GATE = (REPO / "scripts" / "check.ps1").read_text(encoding="utf-8")
WEB_STEP = re.search(r"\{ (npm\S* --prefix web run --silent @args) \}", GATE)


@pytest.mark.skipif(not shutil.which("powershell.exe") or not shutil.which("npm"), reason="needs PowerShell and npm")
def test_the_web_step_passes_the_name_of_the_task_on() -> None:
    """Called as ``npm``, it ran nothing and reported success; an unknown task must fail."""
    assert WEB_STEP
    script = (
        f"$global:LASTEXITCODE = 0; & ([scriptblock]::Create('{WEB_STEP[1]}')) @('no-such-task'); exit $LASTEXITCODE"
    )
    done = subprocess.run(["powershell.exe", "-NoProfile", "-Command", script], cwd=REPO, capture_output=True)
    assert done.returncode != 0


def test_the_gate_fails_when_no_web_test_ran() -> None:
    assert re.search(r"if \(\$web -eq 0 .*\{ \$failed \+= ", GATE)
