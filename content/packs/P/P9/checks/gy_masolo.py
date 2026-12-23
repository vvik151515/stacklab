"""P9 gy-masolo: másolás, amely nem hallgatja el a hibát."""

import ast
import os

# ruff: noqa: F821 - the check runner provides ends_with


def _run(names, have):
    given = {"lista.txt": "".join(n + "\n" for n in names)} | {f"forras/{n}": text for n, text in have.items()}
    out, after, left = ends_with(given)
    saved = {n.removeprefix("mentes/"): text for n, text in after.items() if n.startswith("mentes/")}
    return [line.strip() for line in out.splitlines() if line.strip()], left.strip(), saved


def check_all(solution, stdout):
    """minden fájl megvan"""
    have = {"a.txt": "egy\nkettő\r\n", "b.txt": ""}
    out, left, saved = _run(["b.txt", "a.txt"], have)
    assert saved == have, f"a mentes mappában {have} kellene, ez lett: {saved}"
    assert not left, f"minden fájl megvolt, a program mégis leállt ezzel: {left!r}"
    assert out == ["Elmentve: 2 fájl"], f"['Elmentve: 2 fájl'] kellene, ez jött: {out}"


def check_missing(solution, stdout):
    """hiányzó fájlok, a többi elkészül"""
    out, left, saved = _run(["x.txt", "a.txt", "y.txt", "b.txt"], {"a.txt": "1", "b.txt": "2"})
    assert saved == {"a.txt": "1", "b.txt": "2"}, f"a meglévő két fájlnak el kell készülnie, ez lett: {saved}"
    assert out == ["Hiányzik: x.txt", "Hiányzik: y.txt"], f"a két hiányzó fájl neve kellene, ez jött: {out}"
    assert left == "2 fájl nem készült el.", f"a végén '2 fájl nem készült el.' üzenettel kell leállnia; ez jött: {left!r}"


def check_narrow(solution, stdout):
    """a hibakezelés megnevezi, mire számít"""
    with open(os.path.join(os.path.dirname(__file__), "solution.py"), encoding="utf-8") as f:
        tree = ast.parse(f.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler):
            names = {n.id for n in ast.walk(node.type) if isinstance(n, ast.Name)} if node.type else set()
            assert names and not names & {"Exception", "BaseException", "NameError"}, "az except ág még mindig elrejtené a programozási hibát"
