from datetime import datetime, timedelta

ALAK = "%d.%m.%Y %H:%M"


def hossz(sor):
    """(név, időtartam) egy sorból; hibás sornál ValueError."""
    nev, kezdet, veg = sor.split(";")
    tartam = datetime.strptime(veg, ALAK) - datetime.strptime(kezdet, ALAK)
    if tartam < timedelta():
        raise ValueError("a vége korábbi, mint a kezdete")
    return nev, tartam


osszes = {}
with open("hivasok.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        try:
            nev, tartam = hossz(sor)
        except ValueError:
            print(f"Hibás sor ({szam}): {sor}")
            continue
        osszes[nev] = osszes.get(nev, timedelta()) + tartam

for nev in sorted(osszes, key=lambda n: osszes[n], reverse=True):
    print(f"{nev}: {round(osszes[nev].total_seconds() / 60)} perc")
