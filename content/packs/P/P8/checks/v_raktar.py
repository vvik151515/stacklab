"""P8 v-raktar: készlet több napi mozgásfájlból, hibalistával."""

import pathlib

# ruff: noqa: F821 - the check runner provides with_files

A = "mozgasok/2030-01-01.txt"
B = "mozgasok/2030-01-02.txt"


def _elsewhere(given):
    """Ugyanaz egy olyan gépen, amelyik fordított sorrendben sorolja fel a mappát."""
    real = pathlib.Path.glob, pathlib.Path.iterdir
    pathlib.Path.glob = lambda self, *a, **k: iter(sorted(real[0](self, *a, **k), reverse=True))
    pathlib.Path.iterdir = lambda self: iter(sorted(real[1](self), reverse=True))
    try:
        return with_files(given)[1]
    finally:
        pathlib.Path.glob, pathlib.Path.iterdir = real


def _rows(after, name):
    assert name in after, f"nem készült el ez a fájl: {name}; ezek vannak: {sorted(after)}"
    return after[name].splitlines()


def _after(*days):
    return with_files(dict(zip((A, B), days, strict=False)))[1]


def check_stock(solution, stdout):
    """keszlet.txt: több nap együtt, rendezve, a nullás áru is"""
    after = _after("be;tipli;10\nbe;anya;5\n", "ki;tipli;4\nki;anya;5\nbe;csap;7\n")
    got = _rows(after, "keszlet.txt")
    want = ["anya: 0", "csap: 7", "tipli: 6"]
    assert got == want, f"{want} kellene, ez lett: {got}"


def check_too_much(solution, stdout):
    """a túl nagy kivitel hibás, és nem változtat"""
    after = _after("be;tipli;10\nki;tipli;11\nki;tipli;10\nki;csap;1\n")
    assert _rows(after, "keszlet.txt") == ["tipli: 0"], f"csak a tipli szerepelhet, 0-val: {_rows(after, 'keszlet.txt')}"
    want = ["2030-01-01.txt, 2. sor: ki;tipli;11", "2030-01-01.txt, 4. sor: ki;csap;1"]
    assert _rows(after, "hibak.txt") == want, f"{want} kellene, ez lett: {_rows(after, 'hibak.txt')}"


def check_errors(solution, stdout):
    """hibak.txt: minden hibafajta, a fájl nevével és a sorszámmal"""
    after = _after("be;a\n\nbe;a;2;3\nel;a;1\n", "\nbe;a;két\nbe;a;1\nbe;a;-1\n")
    got = _rows(after, "hibak.txt")
    want = [
        "2030-01-01.txt, 1. sor: be;a",
        "2030-01-01.txt, 3. sor: be;a;2;3",
        "2030-01-01.txt, 4. sor: el;a;1",
        "2030-01-02.txt, 2. sor: be;a;két",
        "2030-01-02.txt, 4. sor: be;a;-1",
    ]
    assert got == want, f"{want} kellene, ez lett: {got}"
    assert _rows(after, "keszlet.txt") == ["a: 1"], f"a hibás sorok a készletet is megváltoztatták: {_rows(after, 'keszlet.txt')}"


def check_again(solution, stdout):
    """ismételt futás, tegnapi eredmények mellett"""
    given = {A: "be;a;1\n", "keszlet.txt": "régi: 9\n", "hibak.txt": "régi hiba\n"}
    after = with_files(given)[1]
    assert _rows(after, "keszlet.txt") == ["a: 1"], f"a korábbi készlet is benne maradt: {_rows(after, 'keszlet.txt')}"
    assert _rows(after, "hibak.txt") == [], f"nincs hibás sor, a hibak.txt mégsem üres: {_rows(after, 'hibak.txt')}"


def check_order(solution, stdout):
    """a fájlok név szerinti sorrendben"""
    after = _elsewhere({A: "be;a;3\n", B: "ki;a;3\n"})
    assert _rows(after, "keszlet.txt") == ["a: 0"], "a mappa sorrendje gépenként más; rendezd a fájlokat név szerint"
