"""P7 gy-csoportok: a felülvizsgálat eredménye csoportonként."""


def _todo(add=(), remove=()):
    return {"felvenni": list(add), "kivenni": list(remove)}


def _check(solution, found, want):
    got = solution.csoportonkent(found)
    assert got == want, f"a {found} eltérésekre {want} kellene, de {got!r} lett"


def check_both(solution, stdout):
    """felvenni és kivenni ugyanabban a csoportban"""
    found = {
        "anna": {"hiányzik": ["pénzügy"], "fölös": ["admin"]},
        "bela": {"hiányzik": ["admin"], "fölös": []},
    }
    _check(solution, found, {"pénzügy": _todo(["anna"]), "admin": _todo(["bela"], ["anna"])})


def check_one_side(solution, stdout):
    """az üres lista kulcsa is megvan"""
    _check(solution, {"csilla": {"hiányzik": [], "fölös": ["vpn"]}}, {"vpn": _todo([], ["csilla"])})


def check_sorted(solution, stdout):
    """a nevek rendezve, bármilyen sorrendben érkeznek"""
    names = ["zita", "bela", "dani", "anna"]
    found = {name: {"hiányzik": ["vpn"], "fölös": ["teszt"]} for name in names}
    _check(solution, found, {"vpn": _todo(sorted(names)), "teszt": _todo([], sorted(names))})


def check_empty(solution, stdout):
    """nincs eltérés"""
    _check(solution, {}, {})


def check_old_part(solution, stdout):
    """a felulvizsgal eredménye nem változott"""
    got = solution.felulvizsgal({"anna": ["b", "a"], "bela": ["a"]}, {"anna": ["a", "c"], "bela": ["a"]})
    want = {"anna": {"hiányzik": ["b"], "fölös": ["c"]}}
    assert got == want, f"a felulvizsgal maradjon a régi; {want} kellene, de {got!r} lett"
