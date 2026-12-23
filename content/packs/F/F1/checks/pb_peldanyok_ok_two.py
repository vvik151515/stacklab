def osszesit(szoveg):
    darab = {}
    memoria = {}
    for sor in szoveg.split("\n"):
        mezok = sor.split()
        if not mezok:
            continue
        darab[mezok[0]] = darab.get(mezok[0], 0) + 1
        memoria[mezok[0]] = memoria.get(mezok[0], 0) + int(mezok[2])
    nevek = sorted(darab)
    nevek.sort(key=lambda nev: memoria[nev], reverse=True)
    return [(nev, darab[nev], memoria[nev]) for nev in nevek]
