from pathlib import Path


def feldolgoz(sorok):
    """Kategóriánként az összeg, és a hibás sorok sorszáma."""
    osszegek = {}
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        sor = sor.strip()
        if not sor:
            continue
        mezok = sor.split(";")
        if len(mezok) != 3 or not mezok[2].isdecimal():
            hibasak.append(szam)
            continue
        osszegek[mezok[1]] = osszegek.get(mezok[1], 0) + int(mezok[2])
    return osszegek, hibasak


egyutt = {}
for ut in sorted(Path("kiadasok").iterdir()):
    with open(ut, encoding="utf-8") as f:
        osszegek, hibasak = feldolgoz(f)
    for kategoria, osszeg in osszegek.items():
        egyutt[kategoria] = egyutt.get(kategoria, 0) + osszeg
    sor = f"{ut.stem}: {sum(osszegek.values())} Ft"
    if hibasak:
        sor += f", hibás sorok: {hibasak}"
    print(sor)

with open("jelentes.txt", "w", encoding="utf-8") as f:
    for kategoria in sorted(egyutt):
        print(f"{kategoria}: {egyutt[kategoria]} Ft", file=f)
    print(f"Összesen: {sum(egyutt.values())} Ft", file=f)
