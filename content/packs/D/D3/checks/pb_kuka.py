"""D3 pb-kuka: páros naptári hét."""

from datetime import date, timedelta


def _case(solution, nap, week):
    got = solution.viszik(nap)
    want = week % 2 == 0
    assert got == want, f"{nap}: a naptári hét sorszáma {week}, tehát {want} kellene, de {got!r} lett"


def check_plain(solution, stdout):
    """közönséges hetek, hétfőtől vasárnapig"""
    for k in range(7):
        _case(solution, date(2026, 3, 23) + timedelta(days=k), 13)
        _case(solution, date(2026, 3, 30) + timedelta(days=k), 14)


def check_new_year(solution, stdout):
    """évváltás: a hét ahhoz az évhez tartozik, ahol a csütörtöke van"""
    for nap, week in ((date(2026, 12, 31), 53), (date(2027, 1, 1), 53), (date(2027, 1, 3), 53), (date(2027, 1, 4), 1), (date(2024, 12, 30), 1), (date(2004, 1, 4), 1)):
        _case(solution, nap, week)


def check_year(solution, stdout):
    """egy teljes év minden napja"""
    for k in range(366):
        nap = date(2028, 1, 1) + timedelta(days=k)
        _case(solution, nap, nap.isocalendar()[1])
