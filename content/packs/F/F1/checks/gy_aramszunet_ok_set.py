def allapot(esemenyek):
    memoria, lemez = set(), set()
    for muvelet, nev in esemenyek:
        if muvelet == "ír":
            memoria.add(nev)
        elif muvelet == "töröl":
            memoria = memoria.difference({nev})
        elif muvelet == "kiürít":
            lemez = set(memoria)
        else:
            memoria = set(lemez)
    return sorted(memoria), sorted(lemez)
