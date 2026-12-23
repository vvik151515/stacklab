"""M1 pb-parancsok: a leggyakoribb szomszédos párok, egyenlőségnél ábécé szerint."""


def _expect(solution, parancsok, hany, want):
    before = list(parancsok)
    got = solution.gyakori_parok(parancsok, hany)
    got = [(tuple(par), db) for par, db in got]
    assert got == want, f"gyakori_parok({before!r}, {hany}) értéke {want!r} kellene, de {got!r} lett"
    assert parancsok == before, "a függvény megváltoztatta a kapott listát"


def check_example(solution, stdout):
    """a feladat példája"""
    lista = ["cd", "ls", "cd", "ls", "git status", "git pull", "ls", "git status", "git pull", "cd", "ls"]
    _expect(solution, lista, 2, [(("cd", "ls"), 3), (("git status", "git pull"), 2)])


def check_ties(solution, stdout):
    """egyenlő darabszámnál ábécérend"""
    lista = ["z", "a", "b", "c"]
    _expect(solution, lista, 3, [(("a", "b"), 1), (("b", "c"), 1), (("z", "a"), 1)])
    _expect(solution, ["m", "n", "m", "a", "m"], 3, [(("a", "m"), 1), (("m", "a"), 1), (("m", "n"), 1)])


def check_repeat(solution, stdout):
    """önmagát követő parancs"""
    _expect(solution, ["ls", "ls", "ls"], 5, [(("ls", "ls"), 2)])


def check_few(solution, stdout):
    """egy vagy nulla parancsból nincs pár"""
    _expect(solution, [], 3, [])
    _expect(solution, ["ls"], 3, [])
