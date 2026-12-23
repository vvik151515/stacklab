from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo


def esemeny(sor):
    """(világidő, gép, állapot) egy sorból; hibás sornál ValueError."""
    mikor, gep, allapot = sor.split(";")
    t = datetime.fromisoformat(mikor)
    if t.tzinfo is None:
        raise ValueError("hiányzik az eltolás")
    if allapot not in ("LEÁLLT", "ELINDULT"):
        raise ValueError(f"ismeretlen állapot: {allapot}")
    return t.replace(tzinfo=timezone.utc), gep, allapot


esemenyek = []
try:
    with open("esemenyek.txt", encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            sor = sor.strip()
            if not sor:
                continue
            try:
                esemenyek.append(esemeny(sor))
            except ValueError:
                print(f"Hibás sor ({szam}): {sor}")
except FileNotFoundError:
    raise SystemExit("Nincs esemenyek.txt.")

osszes = {}
leallt = {}
for mikor, gep, allapot in sorted(esemenyek):
    osszes.setdefault(gep, timedelta())
    if allapot == "LEÁLLT":
        leallt.setdefault(gep, mikor)
    elif gep in leallt:
        osszes[gep] += mikor - leallt.pop(gep)

for gep in sorted(osszes):
    kesz = f"{gep}: {round(osszes[gep].total_seconds() / 60)} perc"
    if gep in leallt:
        kesz += f", áll {leallt[gep].astimezone(ZoneInfo('Europe/Budapest')):%Y-%m-%d %H:%M} óta"
    print(kesz)
