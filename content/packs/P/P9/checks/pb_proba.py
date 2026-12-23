"""P9 pb-proba: a tanuló állításai jó és hibás jegy függvényeken."""

import ast
import contextlib
import io
import os


def _grade(pont):
    return next((jegy for hatar, jegy in ((90, 5), (80, 4), (65, 3), (50, 2)) if pont >= hatar), 1)


def _good(pont):
    if not 0 <= pont <= 100:
        raise ValueError(f"0 és 100 közötti pont kell, ez jött: {pont}")
    return _grade(pont)


def _bounded(low, high):
    def jegy(pont):
        if not low <= pont <= high:
            raise ValueError(f"rossz pont: {pont}")
        return _grade(pont)

    return jegy


def _tree():
    with open(os.path.join(os.path.dirname(__file__), "solution.py"), encoding="utf-8") as f:
        return ast.parse(f.read())


def _passes(jegy):
    """Lefut-e a tanuló programja, ha a jegy függvény helyén ez áll?"""
    tree = _tree()
    tree.body = [n for n in tree.body if not (isinstance(n, ast.FunctionDef) and n.name == "jegy")]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(tree, "solution.py", "exec"), {"__name__": "__main__", "jegy": jegy})
    except Exception:
        return False
    return True


def _caught(bad):
    missed = [name for name, jegy in bad if _passes(jegy)]
    assert not missed, f"a próbáid ezt a hibás változatot átengedik: {missed[0]}"


def check_count(solution, stdout):
    """legalább öt assert"""
    found = sum(isinstance(n, ast.Assert) for n in ast.walk(_tree()))
    assert found >= 5, f"öt assert kell, most {found} van"


def check_good(solution, stdout):
    """a helyes függvényen minden állítás igaz"""
    assert _passes(_good), "egy állítás a helyes függvényen is elbukik; számold végig a leírásból a várt értéket"


def check_silent(solution, stdout):
    """megfogja, ha a függvény nem szól"""
    _caught([
        ("a 101 pontot is elfogadja", _bounded(0, 1000)),
        ("a −1 pontot is elfogadja", _bounded(-1000, 100)),
        ("rossz pontra None értéket ad", lambda pont: _grade(pont) if 0 <= pont <= 100 else None),
    ])


def check_strict(solution, stdout):
    """megfogja, ha jó adatra is szól"""
    _caught([("a 0 pontra is szól", _bounded(1, 100)), ("a 100 pontra is szól", _bounded(0, 99))])
