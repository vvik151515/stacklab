"""D3 pb-kartya: hány nap van még a lejáratig."""

from datetime import date


def _case(solution, ma, lejarat, want):
    got = solution.hatra(ma, lejarat)
    assert got == want, f"hatra({ma}, {lejarat}): {want!r} kellene, de {got!r} lett"


def check_before(solution, stdout):
    """a lejárat előtt, hónap- és évváltáson át is"""
    _case(solution, date(2026, 2, 27), date(2026, 3, 11), "még 12 nap")
    _case(solution, date(2028, 2, 28), date(2028, 3, 1), "még 2 nap")
    _case(solution, date(2026, 12, 31), date(2027, 1, 1), "még 1 nap")
    _case(solution, date(2026, 1, 1), date(2027, 1, 1), "még 365 nap")


def check_same_day(solution, stdout):
    """a lejárat napja"""
    _case(solution, date(2026, 3, 11), date(2026, 3, 11), "ma jár le")


def check_after(solution, stdout):
    """a lejárat után"""
    _case(solution, date(2026, 3, 12), date(2026, 3, 11), "1 napja lejárt")
    _case(solution, date(2026, 3, 2), date(2026, 2, 27), "3 napja lejárt")
