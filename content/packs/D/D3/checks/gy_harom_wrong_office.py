from datetime import datetime, timezone
from zoneinfo import ZoneInfo

BUDAPEST = ZoneInfo("Europe/Budapest")


def pillanat(rendszer, szoveg):
    """Az időpont világidőben, a rendszer írásmódja szerint; ha nem értelmezhető, ValueError."""
    if rendszer == "bolt":
        t = datetime.fromisoformat(szoveg)
        if t.tzinfo is None:
            raise ValueError("hiányzik az eltolás")
    elif rendszer == "iroda":
        t = datetime.strptime(szoveg, "%d.%m.%Y %H:%M").replace(tzinfo=timezone.utc)
    elif rendszer == "web":
        t = datetime.fromtimestamp(int(szoveg), tz=timezone.utc)
    else:
        raise ValueError(f"ismeretlen rendszer: {rendszer}")
    return t.astimezone(timezone.utc)


mozgasok = []
with open("mozgasok.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        try:
            rendszer, mikor, mi = sor.split("|")
            mozgasok.append((pillanat(rendszer, mikor), rendszer, mi))
        except ValueError:
            print(f"Hibás sor ({szam}): {sor}")

for mikor, rendszer, mi in sorted(mozgasok):
    print(f"{mikor.astimezone(BUDAPEST):%Y-%m-%d %H:%M} {rendszer}: {mi}")
