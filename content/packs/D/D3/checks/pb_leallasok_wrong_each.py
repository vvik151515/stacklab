from datetime import datetime, timedelta


def osszegzes(leallasok):
    osszes = 0
    leghosszabb = timedelta()
    kezdete = None
    for kezdet, veg in leallasok:
        hossz = veg - kezdet
        osszes += round(hossz.total_seconds() / 60)
        if kezdete is None or hossz > leghosszabb:
            leghosszabb = hossz
            kezdete = kezdet
    return osszes, kezdete
