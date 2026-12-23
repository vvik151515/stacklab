from datetime import datetime, timedelta


def osszegzes(leallasok):
    """(összes perc, a leghosszabb leállás kezdete); üres listára (0, None)."""
    osszes = timedelta()
    leghosszabb = timedelta()
    kezdete = None
    for kezdet, veg in leallasok:
        hossz = veg - kezdet
        osszes += hossz
        if kezdete is None or hossz > timedelta():
            leghosszabb = hossz
            kezdete = kezdet
    return round(osszes.total_seconds() / 60), kezdete


print(osszegzes([(datetime(2026, 5, 4, 23, 50), datetime(2026, 5, 5, 0, 10))]))
