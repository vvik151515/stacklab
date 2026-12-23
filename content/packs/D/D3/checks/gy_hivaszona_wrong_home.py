from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ALAK = "%d.%m.%Y %H:%M"


def vilagido(szoveg, zona):
    """A zóna órája szerint felírt időpont világidőben."""
    return datetime.strptime(szoveg, ALAK).replace(tzinfo=zona).astimezone(timezone.utc)


def hossz(sor):
    """(név, időtartam) egy sorból; hibás sornál ValueError."""
    mezok = sor.split(";")
    if len(mezok) == 3:
        mezok.append("Europe/Budapest")
    nev, kezdet, veg, hely = mezok
    try:
        zona = ZoneInfo(hely) and ZoneInfo("Europe/Budapest")
    except KeyError:
        raise ValueError(f"ismeretlen időzóna: {hely}")
    tartam = vilagido(veg, zona) - vilagido(kezdet, zona)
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

for nev in sorted(osszes, key=lambda n: (-osszes[n], n)):
    print(f"{nev}: {round(osszes[nev].total_seconds() / 60)} perc")
