"""The comparison of a prediction with the real output. Node runs the page's own function (ADR 0026)."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

import pytest

pytestmark = pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
MODULE = (Path(__file__).resolve().parents[1] / "web" / "src" / "predict.ts").as_uri()


def node(function: str, *calls: list[Any], module: str = MODULE) -> Any:
    script = f"""
import * as m from "{module}";
let text = "";
for await (const part of process.stdin) text += part;
console.log(JSON.stringify(JSON.parse(text).map((a) => m.{function}(...a))));
"""
    run = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        input=json.dumps(calls),
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    assert run.returncode == 0, run.stderr
    return json.loads(run.stdout)


def test_the_first_different_line_is_named() -> None:
    out = node(
        "compare",
        ["7\n8", "7\r\n8\r\n"],
        ["7 \n8\n\n", "7\n8"],  # what cannot be seen does not count
        ["7\n9\n1", "7\n8\n2"],
        ["7", "7\n8"],
        ["7\n8", "7"],
        ["", "\n\n"],
        ["a", ""],
        ["  7", "7"],
        ["a  b", "a b"],
        ["7\n\n8", "7\n8"],
    )
    assert [(o["right"], o["line"], o["guessed"], o["printed"], o["spaces"]) for o in out] == [
        (True, 0, None, None, False),
        (True, 0, None, None, False),
        (False, 2, "9", "8", False),
        (False, 2, None, "8", False),
        (False, 2, "8", None, False),
        (True, 0, None, None, False),
        (False, 1, "a", None, False),
        (False, 1, "  7", "7", True),
        (False, 1, "a  b", "a b", True),
        (False, 2, "", "8", False),
    ]


def test_the_error_is_found_by_its_name() -> None:
    trace = 'Traceback (most recent call last):\n  File "x.py", line 1, in <module>\n    int("a")\n'
    names = node(
        "errorName",
        [trace + "ValueError: invalid literal: 'a'\n"],
        ['  File "x.py", line 1\n    print("a\n          ^\nSyntaxError: unterminated string literal\n'],
        [trace + "json.decoder.JSONDecodeError: Expecting value\n"],
        [trace + "KeyboardInterrupt\n"],
        [""],
    )
    assert names == ["ValueError", "SyntaxError", "JSONDecodeError", "KeyboardInterrupt", ""]
    same = node(
        "sameError", ["valueerror ", "ValueError"], ["ValueError: rossz", "ValueError"], ["Type", "TypeError"], ["", ""]
    )
    assert same == [True, True, False, False]


def test_the_line_number_gets_the_right_article() -> None:
    calls = [[1, False], [2, False], [5, True], [10, True]]
    assert node("firstDifference", *calls, module=MODULE.replace("predict.ts", "labels.ts")) == [
        "✗ Az első eltérés az 1. sorban van",
        "✗ Az első eltérés a 2. sorban van",
        "Majdnem: az 5. sorban csak a szóközök térnek el",
        "Majdnem: a 10. sorban csak a szóközök térnek el",
    ]
