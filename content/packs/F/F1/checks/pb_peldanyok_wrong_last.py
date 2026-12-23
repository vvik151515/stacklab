def osszesit(szoveg):
    programok = {}
    for sor in szoveg.splitlines():
        nev, azonosito, mib = sor.split()
        programok[nev] = (1, int(mib))
    return sorted([(n, p, o) for n, (p, o) in programok.items()], key=lambda h: (-h[2], h[0]))
