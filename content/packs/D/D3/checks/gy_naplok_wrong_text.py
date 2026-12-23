folder.write('idopont.py', r'''from datetime import datetime, timezone


def vilagido(szoveg):
    """ISO-alakú, eltolást is tartalmazó időpont világidőben; más szövegre ValueError."""
    t = datetime.fromisoformat(szoveg)
    if t.tzinfo is None:
        raise ValueError(f"hiányzik az eltolás: {szoveg}")
    return t.astimezone(timezone.utc)
''')
folder.write('teszt_idopont.py', r'''from idopont import vilagido


def szol(szoveg):
    """Igaz, ha a vilagido erre a szövegre ValueError kivételt ad."""
    try:
        vilagido(szoveg)
    except ValueError:
        return True
    return False


assert vilagido("2026-01-15T12:00:00+01:00").isoformat() == "2026-01-15T11:00:00+00:00"
assert vilagido("2026-07-15T12:00:00+02:00").isoformat() == "2026-07-15T10:00:00+00:00"
assert vilagido("2026-03-01T00:30:00+01:00").isoformat() == "2026-02-28T23:30:00+00:00"
assert szol("2026-01-15T12:00:00")
assert szol("--- karbantartás")
print("Rendben")
''')
folder.write('osszefesul.py', r'''from pathlib import Path

from idopont import vilagido

fajlok = sorted(Path("naplok").glob("*.log"))
if not fajlok:
    raise SystemExit("A naplok mappában nincs egyetlen .log fájl sem.")

# beolvasás
bejegyzesek = []
kimaradt = 0
for fajl in fajlok:
    with open(fajl, encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            if not sor.strip():
                continue
            mikor, koz, uzenet = sor.strip().partition(" ")
            try:
                bejegyzesek.append((vilagido(mikor), fajl.stem, szam, uzenet))
            except ValueError:
                print(f"Kimaradt: {fajl.name}, {szam}. sor")
                kimaradt += 1

# kiírás időrendben
with open("kozos.log", "w", encoding="utf-8") as f:
    for mikor, gep, szam, uzenet in sorted(bejegyzesek, key=lambda b: str(b[0].hour)):
        print(mikor.isoformat(), gep, uzenet, file=f)

if kimaradt:
    raise SystemExit(f"{kimaradt} sor nem értelmezhető, a kozos.log hiányos.")
print(f"Összefésülve: {len(bejegyzesek)} bejegyzés")
''')
