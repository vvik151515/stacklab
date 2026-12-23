"""D3 pb-leallasok: összes perc és a leghosszabb leállás kezdete."""

from datetime import datetime

A = (datetime(2026, 5, 4, 23, 50), datetime(2026, 5, 5, 0, 10))
B = (datetime(2026, 5, 5, 8, 10), datetime(2026, 5, 6, 10, 15))
C = (datetime(2026, 5, 7, 12, 0), datetime(2026, 5, 7, 12, 45))


def _case(solution, leallasok, perc, kezdet, what):
    got = solution.osszegzes(list(leallasok))
    assert isinstance(got, tuple) and len(got) == 2, f"{what}: két értéket kellene visszaadnia, ez jött: {got!r}"
    assert got[0] == perc, f"{what}: az összeg {perc} perc kellene, de {got[0]!r} lett"
    assert got[1] == kezdet, f"{what}: a leghosszabb kezdete {kezdet} kellene, de {got[1]} lett"


def check_total(solution, stdout):
    """több leállás, köztük egy napnál hosszabb"""
    _case(solution, [A, B, C], 1630, B[0], "három leállás")
    _case(solution, [B, A], 1585, B[0], "a leghosszabb elöl áll")
    _case(solution, [A, C], 65, C[0], "a leghosszabb hátul áll")


def check_one(solution, stdout):
    """egyetlen leállás, és egy üres lista"""
    _case(solution, [A], 20, A[0], "egyetlen leállás")
    _case(solution, [], 0, None, "üres lista")


def check_rounding(solution, stdout):
    """percre csak a végén váltunk"""
    rövid = [(datetime(2026, 5, 4, 10, k), datetime(2026, 5, 4, 10, k + 1, 30)) for k in range(0, 40, 2)]
    _case(solution, rövid, 30, rövid[0][0], "húsz darab, egyenként 90 másodperces leállás")
