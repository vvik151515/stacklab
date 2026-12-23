folder.write('lista.py', r'''def nevek(sorok):
    """A listán szereplő fájlnevek; mappát is tartalmazó sornál ValueError."""
    talalt = []
    for szam, sor in enumerate(sorok, start=1):
        nev = sor.strip()
        if not nev or nev.startswith("#"):
            continue
        if "/" in nev or "\\" in nev:
            raise ValueError(f"{szam}. sor: csak fájlnév lehet, mappa nem, ez jött: {nev}")
        talalt.append(nev)
    return talalt
''')
folder.write('teszt_lista.py', r'''from lista import nevek


def szol(sorok):
    """Igaz, ha a nevek ezekre a sorokra ValueError kivételt ad."""
    try:
        nevek(sorok)
    except ValueError:
        return True
    return False


assert nevek([]) == []
assert nevek(["# megjegyzés\n", "\n", " a.txt\n", "b.txt"]) == ["a.txt", "b.txt"]
assert szol(["a.txt\n", "../titok.txt\n"])
assert szol(["mappa\\a.txt"])
print("Rendben")
''')
folder.write('mentes.py', r'''from pathlib import Path

from lista import nevek

try:
    with open("lista.txt", encoding="utf-8") as f:
        fajlok = nevek(f)
except FileNotFoundError:
    raise SystemExit("Nincs lista.txt. A program mappájából indítsd.")
except ValueError as hiba:
    raise SystemExit(f"lista.txt, {hiba}")

cel = Path("mentes")
cel.mkdir(exist_ok=True)
for regi in cel.iterdir():
    regi.unlink()
kimaradt = 0
for nev in fajlok:
    try:
        adat = (Path("forras") / nev).read_bytes()
    except FileNotFoundError:
        print("Kimaradt:", nev)
        kimaradt += 1
        continue
    uj = cel / f"{nev}.uj"
    uj.write_bytes(adat)
    uj.replace(cel / nev)

if kimaradt:
    raise SystemExit(f"{kimaradt} fájl kimaradt a mentésből.")
print(f"Elmentve: {len(fajlok)} fájl")
''')
