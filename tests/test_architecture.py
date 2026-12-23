"""Which part of the engine may use which (docs/engineering/architecture.md).

A new import that breaks the order fails here.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

from stacklab.server import routes

ENGINE = Path(__file__).resolve().parents[1] / "engine" / "stacklab"

# The package, and the packages it must not know about.
MUST_NOT_USE = {
    "viz": {"core", "lab", "learning", "storage", "server", "qa", "cli"},
    "lab": {"learning", "storage", "server", "qa", "cli"},
    "core": {"learning", "storage", "server", "qa", "cli"},
    "export": {"learning", "storage", "server", "qa", "cli"},
    "storage": {"learning", "server", "qa", "cli"},
    "learning": {"storage", "server", "qa", "cli"},
    "server": {"cli"},
    "qa": {"cli"},
}


def used_by(package: str) -> set[tuple[str, str]]:
    """(file, package it imports) for every import of the engine's own code."""
    out = set()
    for file in (ENGINE / package).rglob("*.py"):
        for node in ast.walk(ast.parse(file.read_text(encoding="utf-8"))):
            if isinstance(node, ast.ImportFrom) and node.module == "stacklab":
                out |= {(file.name, a.name) for a in node.names}
            elif isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("stacklab."):
                out.add((file.name, node.module.split(".")[1]))
    return out


@pytest.mark.parametrize("package", sorted(MUST_NOT_USE))
def test_a_package_does_not_use_the_ones_built_on_it(package: str) -> None:
    assert (ENGINE / package).is_dir()
    wrong = sorted(f"{file} uses {other}" for file, other in used_by(package) if other in MUST_NOT_USE[package])
    assert wrong == []


def test_the_child_programs_need_nothing_from_the_engine() -> None:
    # they run inside the learner's isolated process, where the engine cannot be imported
    children = sorted((ENGINE / "lab").glob("_[a-z]*.py"))
    assert [f.name for f in children] == ["_folder.py", "_harness.py", "_situation.py", "_tracer.py"]
    for file in children:
        assert "stacklab" not in {n.split(".")[0] for n in imported(file)}, file.name


def imported(file: Path) -> set[str]:
    names = set()
    for node in ast.walk(ast.parse(file.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names |= {a.name for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            names.add(node.module or "")
    return names


def test_every_router_is_part_of_the_api() -> None:
    files = {f.stem for f in (ENGINE / "server" / "routes").glob("*.py")} - {"__init__"}
    listed = {str(r.routes[0].endpoint.__module__).rsplit(".", 1)[1] for r in routes.ALL}  # type: ignore[attr-defined]
    assert listed == files
