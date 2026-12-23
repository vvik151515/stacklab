"""P8 gy-tobbhonap: több havi fájl együtt."""

import pathlib

# ruff: noqa: F821 - the check runner provides with_files


def _text(after, name):
    """A fájl tartalma a futás után; a sorvége jel fajtája nem számít."""
    assert name in after, f"nem készült el ez a fájl: {name}; ezek vannak: {sorted(after)}"
    return after[name].replace("\r\n", "\n")


def _elsewhere(given):
    """Ugyanaz egy olyan gépen, amelyik fordított sorrendben sorolja fel a mappát."""
    real = pathlib.Path.glob, pathlib.Path.iterdir
    pathlib.Path.glob = lambda self, *a, **k: iter(sorted(real[0](self, *a, **k), reverse=True))
    pathlib.Path.iterdir = lambda self: iter(sorted(real[1](self), reverse=True))
    try:
        return with_files(given)
    finally:
        pathlib.Path.glob, pathlib.Path.iterdir = real


GIVEN = {
    "kiadasok/2027-01.txt": "d;busz;100\nd;étel;50\n",
    "kiadasok/2027-02.txt": "d;étel\n\nd;étel;30\nd;x;sok\n",
    "kiadasok/2027-03.txt": "d;busz;7\n",
    "kiadasok/leiras.md": "d;étel;1000\n",
    "jelentes.txt": "tegnapi: 1 Ft\n",
}


def check_report(solution, stdout):
    """jelentes.txt: az összes hónap együtt"""
    got = _text(with_files(GIVEN)[1], "jelentes.txt").splitlines()
    want = ["busz: 107 Ft", "étel: 80 Ft", "Összesen: 187 Ft"]
    assert got == want, f"{want} kellene, ez lett: {got}"


def check_months(solution, stdout):
    """a képernyőn hónaponként egy sor, időrendben"""
    want = ["2027-01: 150 Ft", "2027-02: 30 Ft, hibás sorok: [1, 4]", "2027-03: 7 Ft"]
    for out, _ in (with_files(GIVEN), _elsewhere(GIVEN)):
        got = [line.strip() for line in out.splitlines() if line.strip()]
        assert got == want, f"{want} kellene, ez jött: {got}"


def check_function(solution, stdout):
    """a feldolgoz függvény változatlanul működik"""
    got = solution.feldolgoz(["d;a;1\n", "x\n", "d;a;2\n"])
    assert got == ({"a": 3}, [2]), f"a feldolgoz mást ad vissza, mint eddig: {got}"
