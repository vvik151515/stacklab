"""The web tests work on data made by the engine, so the two sides cannot drift apart unnoticed.

``python tests/test_web_data.py`` writes the files again after an intended change.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from stacklab.core.parse import parse_chapter
from stacklab.lab import trace

DATA = Path(__file__).resolve().parents[1] / "web" / "test" / "data"


def recorded(name: str) -> dict[str, Any]:
    if name == "chapter.json":
        return parse_chapter((DATA / "chapter.md").read_text(encoding="utf-8")).to_dict()
    result = trace.trace((DATA / "program.py").read_text(encoding="utf-8"))
    del result["steps"]  # as the server does
    return result


@pytest.mark.parametrize("name", ["chapter.json", "trace.json"])
def test_the_data_of_the_web_tests_is_what_the_engine_makes_now(name: str) -> None:
    assert json.loads((DATA / name).read_text(encoding="utf-8")) == json.loads(json.dumps(recorded(name)))


if __name__ == "__main__":
    for name in ("chapter.json", "trace.json"):
        text = json.dumps(recorded(name), ensure_ascii=False, indent=1) + "\n"
        (DATA / name).write_text(text, encoding="utf-8", newline="\n")
