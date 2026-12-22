"""The reference CI workflow runs the same tools as the local gate (ADR 0008)."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[1]


def _signatures(commands: list[str]) -> set[str]:
    """'uv run --frozen python -I -m stacklab.privacy.scan --repo-root .' -> 'stacklab.privacy.scan'."""
    sigs = set()
    for cmd in commands:
        m = re.search(r"uv run --frozen (.+)", cmd)
        if not m:
            continue
        words = [w for w in m.group(1).split() if not w.startswith("-") and w != "python"]
        sigs.add(" ".join(words[:2]) if words[0] in ("ruff", "stacklab") else words[0])
    return sigs


def test_workflow_matches_local_gate() -> None:
    gate = (REPO / "scripts" / "check.ps1").read_text(encoding="utf-8")
    local = _signatures(re.findall(r"Invoke-Step ['\"].+?['\"]\s+\{([^}]*)\}", gate))
    wf = yaml.safe_load((REPO / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8"))
    runs = [line for s in wf["jobs"]["checks"]["steps"] for line in str(s.get("run", "")).splitlines()]
    assert len(local) >= 8
    assert local <= _signatures(runs), local - _signatures(runs)
