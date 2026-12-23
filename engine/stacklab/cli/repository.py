"""The repository itself: ``status``, and the guards that stand before a push."""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

from stacklab import FEATURE_LEVEL, __version__, registry
from stacklab.cli.common import Commands, Course, repo_root
from stacklab.gh import repo_check as visibility
from stacklab.privacy import scan
from stacklab.qa import no_stub as stubs

NEXT_STEP_MARKER = "## Következő lépés"


def next_step(devnotes: Path | None) -> str:
    """The next step from the private handover notes, if configured."""
    handover = devnotes / "HANDOVER.md" if devnotes else None
    if handover is None or not handover.is_file():
        return "next step: see docs/project/roadmap.md (no local handover notes configured)"
    text = handover.read_text(encoding="utf-8")
    if NEXT_STEP_MARKER not in text:
        return f"next step: {handover.name} has no '{NEXT_STEP_MARKER}' section"
    section = text.split(NEXT_STEP_MARKER, 1)[1].split("\n## ", 1)[0].strip()
    return f"Következő lépés ({handover.name}):\n{section}"


def status(_: argparse.Namespace) -> int:
    course = Course.here()

    def git(*a: str) -> str:
        p = subprocess.run(["git", *a], cwd=course.root, capture_output=True, text=True, check=False)
        return p.stdout.strip() if p.returncode == 0 else "(unavailable)"

    print(f"stacklab {__version__} · feature level {FEATURE_LEVEL}")
    print(f"branch: {git('rev-parse', '--abbrev-ref', 'HEAD')}")
    print(f"last commit: {git('log', '-1', '--format=%h %s')}")
    dirty = git("status", "--porcelain")
    print(f"working tree: {'clean' if not dirty else str(len(dirty.splitlines())) + ' change(s)'}")
    print()
    print(next_step(course.config.devnotes))

    states = registry.compute(course.reg, course.config.pack_roots)
    each = [v for s in states for v in s.states.values()]
    done = sum(v is registry.State.DONE for v in each)
    available = sum(v is not registry.State.NOT_AVAILABLE for v in each)
    print(f"\ncurriculum: {len(states)} chapters; {done}/{available} available chapter-dimensions done")
    return 0


def no_stub(_: argparse.Namespace) -> int:
    return stubs.main([str(repo_root() / "engine" / "stacklab")])


def repo_check(args: argparse.Namespace) -> int:
    return visibility.main(["--repo-root", str(repo_root()), *(["--record-id"] if args.record_id else [])])


def privacy_scan(args: argparse.Namespace) -> int:
    return scan.main(["--repo-root", str(repo_root()), *args.rest])


def register(commands: Commands) -> None:
    p = commands.add_parser("status", help="show git state, the next step and a curriculum summary")
    p.set_defaults(run=status)

    p = commands.add_parser("no-stub", help="fail if engine code contains placeholders")
    p.set_defaults(run=no_stub)

    p = commands.add_parser("repo-check", help="verify the GitHub repository and its visibility (authenticated)")
    p.add_argument("--record-id", action="store_true")
    p.set_defaults(run=repo_check)

    p = commands.add_parser("privacy-scan", help="scan for private material")
    p.add_argument("rest", nargs=argparse.REMAINDER)
    p.set_defaults(run=privacy_scan)
