"""D3 pb-tokio: budapesti időpont más városok óráján."""

from datetime import datetime


def _case(solution, kezdet, zona, want):
    got = solution.meghivo(kezdet, zona)
    assert got == want, f"budapesti {kezdet:%Y-%m-%d %H:%M}, {zona}: {want!r} kellene, de {got!r} lett"


def check_tokyo(solution, stdout):
    """Tokió, télen és nyáron"""
    _case(solution, datetime(2026, 1, 20, 15, 0), "Asia/Tokyo", "2026-01-20 23:00")
    _case(solution, datetime(2026, 7, 20, 15, 0), "Asia/Tokyo", "2026-07-20 22:00")
    _case(solution, datetime(2026, 1, 20, 23, 30), "Asia/Tokyo", "2026-01-21 07:30")


def check_west(solution, stdout):
    """nyugat felé: hátrébb jár az óra, akár az előző napon"""
    _case(solution, datetime(2026, 1, 20, 15, 0), "America/New_York", "2026-01-20 09:00")
    _case(solution, datetime(2026, 3, 1, 2, 0), "America/New_York", "2026-02-28 20:00")
    _case(solution, datetime(2026, 3, 20, 15, 0), "America/New_York", "2026-03-20 10:00")


def check_home(solution, stdout):
    """Budapestre a saját idő"""
    _case(solution, datetime(2026, 7, 20, 15, 0), "Europe/Budapest", "2026-07-20 15:00")
