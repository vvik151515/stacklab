"""D3 pb-ezred: ezredmásodperces időbélyegből budapesti idő."""


def _case(solution, ezred, want):
    got = solution.rendeles_ideje(ezred)
    assert got == want, f"rendeles_ideje({ezred}): {want!r} kellene, de {got!r} lett"


def check_winter(solution, stdout):
    """télen egy óra az eltolás"""
    _case(solution, 1774737600000, "2026.03.28. 23:40")
    _case(solution, 1767222000000, "2026.01.01. 00:00")


def check_summer(solution, stdout):
    """nyáron két óra"""
    _case(solution, 1784016000000, "2026.07.14. 10:00")


def check_fraction(solution, stdout):
    """a másodperc törtrésze nem zavar"""
    _case(solution, 1774737659999, "2026.03.28. 23:40")
