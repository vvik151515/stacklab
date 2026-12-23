"""The outcome of one example of a chapter."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ExampleRun:
    id: str | None
    line: int | None
    expect: str
    exit_code: int | None
    seconds: float
    stdout_sha256: str
    passed: bool
    problem: str = ""
    stdout: str = field(default="", repr=False)
