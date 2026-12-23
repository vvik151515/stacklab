"""D3 pb-muszak: a ténylegesen eltelt órák."""

from datetime import datetime


def _case(solution, jott, ment, want):
    got = solution.orak(jott, ment)
    assert isinstance(got, int | float) and abs(got - want) < 0.001, f"{jott} és {ment} között {want} óra telt el, de {got!r} lett"


def check_plain(solution, stdout):
    """közönséges műszakok"""
    _case(solution, datetime(2026, 3, 14, 22, 0), datetime(2026, 3, 15, 6, 0), 8)
    _case(solution, datetime(2026, 7, 1, 7, 30), datetime(2026, 7, 1, 12, 0), 4.5)
    _case(solution, datetime(2026, 7, 1, 7, 0), datetime(2026, 7, 2, 9, 0), 26)


def check_spring(solution, stdout):
    """a rövidebb márciusi éjszaka"""
    _case(solution, datetime(2026, 3, 28, 22, 0), datetime(2026, 3, 29, 6, 0), 7)
    _case(solution, datetime(2026, 3, 29, 1, 30), datetime(2026, 3, 29, 3, 0), 0.5)


def check_autumn(solution, stdout):
    """a hosszabb októberi éjszaka"""
    _case(solution, datetime(2026, 10, 24, 22, 0), datetime(2026, 10, 25, 6, 0), 9)


def check_after(solution, stdout):
    """az átállítás utáni nap már közönséges"""
    _case(solution, datetime(2026, 3, 29, 8, 0), datetime(2026, 3, 29, 16, 0), 8)
