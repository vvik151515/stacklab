def allapot(esemenyek):
    memoria = set()
    lemez = set()
    for muvelet, nev in esemenyek:
        if muvelet == "ír":
            memoria.add(nev)
        elif muvelet == "töröl":
            memoria = memoria.difference({nev})
        elif muvelet == "kiürít":
            lemez = lemez.union(memoria)
        elif muvelet == "áramszünet":
            memoria = set(lemez)
    return sorted(memoria), sorted(lemez)
