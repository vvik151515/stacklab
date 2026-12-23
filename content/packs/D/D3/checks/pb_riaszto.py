"""D3 pb-riaszto: két óránál hosszabb csend, egy napon túl is."""

from datetime import datetime, timedelta


def _state(solution, silent, want):
    most = datetime(2026, 5, 6, 12, 0)
    got = solution.allapot(most - silent, most)
    assert got == want, f"{silent} csend után {want!r} kellene, de {got!r} lett"


def check_days(solution, stdout):
    """egy napnál hosszabb csend"""
    for silent in (timedelta(days=1), timedelta(days=1, hours=1), timedelta(days=3, minutes=5), timedelta(days=40)):
        _state(solution, silent, "RIASZTÁS")


def check_hours(solution, stdout):
    """egy napon belül, a határ két oldalán"""
    _state(solution, timedelta(), "rendben")
    _state(solution, timedelta(hours=1, minutes=59), "rendben")
    _state(solution, timedelta(hours=2), "rendben")
    _state(solution, timedelta(hours=2, seconds=1), "RIASZTÁS")
    _state(solution, timedelta(hours=3), "RIASZTÁS")
