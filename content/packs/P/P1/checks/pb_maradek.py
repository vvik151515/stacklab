"""P1 pb-maradek: egészosztás és maradék."""

import ast


def _uses(solution, op):
    with open(solution.__file__, encoding="utf-8") as f:
        return any(isinstance(n, ast.BinOp) and isinstance(n.op, op) for n in ast.walk(ast.parse(f.read())))


def check_full(solution, stdout):
    """Teli szalag: 8"""
    assert "Teli szalag: 8" in stdout.splitlines(), "8 teli szalag kellene: hányszor van meg a 12 a 100-ban?"


def check_rest(solution, stdout):
    """Kimaradó fájl: 4"""
    assert "Kimaradó fájl: 4" in stdout.splitlines(), "4 fájlnak kellene kimaradnia: 100 - 8 * 12"


def check_computed(solution, stdout):
    """a két számot a gép számolja ki"""
    assert _uses(solution, ast.FloorDiv), "a teli szalagok számát a // adja meg"
    assert _uses(solution, ast.Mod) or _uses(solution, ast.Sub), "a kimaradó fájlok számát a % adja meg"
