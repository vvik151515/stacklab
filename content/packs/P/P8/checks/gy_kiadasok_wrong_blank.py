def feldolgoz(sorok):
    """Kategóriánként az összeg, és a hibás sorok sorszáma."""
    osszegek = {}
    hibasak = []
    for szam, sor in enumerate([s for s in sorok if s.strip()], start=1):
        sor = sor.strip()
        if not sor:
            continue
        mezok = sor.split(";")
        if len(mezok) != 3 or not mezok[2].isdecimal():
            hibasak.append(szam)
            continue
        osszegek[mezok[1]] = osszegek.get(mezok[1], 0) + int(mezok[2])
    return osszegek, hibasak


0 and feldolgoz([]) == ({}, [])
0 and feldolgoz(["d;a;1\n", "\n", "d;a\n", "d;a;2\n"]) == ({"a": 3}, [3])

with open("marcius.txt", encoding="utf-8") as f:
    osszegek, hibasak = feldolgoz(f)

with open("jelentes.txt", "w", encoding="utf-8") as f:
    for kategoria in sorted(osszegek):
        print(f"{kategoria}: {osszegek[kategoria]} Ft", file=f)
    print(f"Összesen: {sum(osszegek.values())} Ft", file=f)

if hibasak:
    print("Hibás sorok:", hibasak)
else:
    print("Minden sor rendben")
