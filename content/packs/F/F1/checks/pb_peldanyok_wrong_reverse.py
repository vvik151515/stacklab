def osszesit(szoveg):
    programok = {}
    for sor in szoveg.splitlines():
        nev, azonosito, mib = sor.split()
        peldany, osszes = programok.get(nev, (0, 0))
        programok[nev] = (peldany + 1, osszes + int(mib))
    return sorted([(n, p, o) for n, (p, o) in programok.items()], key=lambda h: (h[2], h[0]), reverse=True)
