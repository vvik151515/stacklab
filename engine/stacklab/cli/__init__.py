"""Command-line entry point: ``stacklab <command>``.

Each module holds the commands of one task area, and adds them to the parser
in its ``register``. A command is a function that takes the parsed arguments
and returns the exit code.
"""

from __future__ import annotations

import argparse

from stacklab import __version__
from stacklab.cli import app, copies, course, learner, repository


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="stacklab")
    parser.add_argument("--version", action="version", version=f"stacklab {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)
    for module in (app, learner, copies, course, repository):
        module.register(commands)
    args = parser.parse_args(argv)
    result: int = args.run(args)
    return result
