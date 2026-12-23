folder.write('szamolas.py', r'''def osszesit(sorok):
    """Sportonként a percek, és a hibás sorok sorszáma."""
    percek = {}
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        sor = sor.strip()
        if not sor:
            continue
        mezok = sor.split(";")
        if len(mezok) != 3 or not mezok[2].isdecimal():
            hibasak.append(szam)
            continue
        percek[mezok[1]] = percek.get(mezok[1], 0) + int(mezok[2])
    return percek, hibasak


def beolvas(ut):
    with open(ut, encoding="utf-8") as f:
        return osszesit(f)
''')
folder.write('teszt_szamolas.py', r'''from szamolas import osszesit

assert osszesit([]) == ({}, [])
assert osszesit(["n;futás;30\n", "n;futás;5\n"]) == ({"futás": 35}, [])
assert osszesit(["\n", "n;jóga\n", "n;jóga;x\n"]) == ({}, [2, 3])
print("Rendben")
''')
folder.write('osszesito.py', r'''from pathlib import Path

from szamolas import osszesit

egyutt = {}
for ut in sorted(Path("adatok").glob("*.txt")):
    with open(ut, encoding="utf-8") as f:
        percek, hibasak = osszesit(f)
    for szam in hibasak:
        print(f"{ut.name}, {szam}. sor")
    for sport, perc in percek.items():
        egyutt[sport] = egyutt.get(sport, 0) + perc

with open("jelentes.txt", "w", encoding="utf-8") as f:
    for sport, perc in sorted(egyutt.items(), key=lambda par: (-par[1], par[0])):
        print(f"{sport}: {perc} perc", file=f)
print("Kész:", len(egyutt), "sport")
''')
