"""E1a gy-olvasonaplo: két hiba egy összesítőben."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_sum(solution, stdout):
    """1. bejelentés: minden könyv beleszámít"""
    _eq(solution.osszesit(["Zoli;A;240", "Zoli;B;180", "Eta;C;50", "Zoli;D;120"]), {"Zoli": 540, "Eta": 50}, "az érték")
    _eq(solution.osszesit([]), {}, "üres naplónál az érték")


def check_order(solution, stdout):
    """2. bejelentés: a rangsor számok szerint megy"""
    _eq(solution.rangsor({"Lili": 95, "Marci": 240}), ["240 oldal: Marci", "95 oldal: Lili"], "az érték")
    _eq(solution.rangsor({"A": 1020, "B": 540, "C": 8}), ["1020 oldal: A", "540 oldal: B", "8 oldal: C"], "az érték")


def check_whole(solution, stdout):
    """a teljes program"""
    assert "['1020 oldal: Eta', '540 oldal: Zoli']" in stdout, "a kiírt rangsor: " + stdout.strip()[-200:]
