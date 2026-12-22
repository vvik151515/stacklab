"""no-stub gate over engine code."""

from __future__ import annotations

from pathlib import Path

from stacklab.quality.no_stub import check_source, check_tree

REPO = Path(__file__).resolve().parents[1]
MARK = "TO" + "DO"  # kept out of this file's own comments


def test_flags_placeholders() -> None:
    src = (
        "def a():\n    pass\n\n"
        "def b():\n    '''doc'''\n\n"
        "def c():\n    ...\n\n"
        "def d():\n    raise NotImplementedError\n\n"
        f"x = 1  # {MARK} later\n"
    )
    msgs = [s.message for s in check_source(src, "m.py")]
    assert msgs == [
        "function 'a' has an empty body",
        "function 'b' has an empty body",
        "function 'c' has an empty body",
        "raise NotImplementedError",
        f"placeholder comment: # {MARK} later",
    ]


def test_allows_protocols_abstract_and_overloads() -> None:
    src = (
        "from typing import Protocol, overload\nfrom abc import abstractmethod\n\n"
        "class P(Protocol):\n    def f(self) -> int: ...\n\n"
        "class Base:\n    @abstractmethod\n    def g(self) -> int: ...\n\n"
        "@overload\ndef h(x: int) -> int: ...\n"
        "def h(x):\n    return x\n"
    )
    assert check_source(src, "m.py") == []


def test_engine_has_no_stubs() -> None:
    assert check_tree(REPO / "engine" / "stacklab") == []
