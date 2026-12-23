def allapot(esemenyek):
    memoria = []
    lemez = []
    for muvelet, nev in esemenyek:
        if muvelet == "ír":
            memoria.append(nev)
        elif muvelet == "töröl" and nev in memoria:
            memoria.remove(nev)
        elif muvelet == "kiürít":
            lemez = list(memoria)
        elif muvelet == "áramszünet":
            memoria = list(lemez)
    return sorted(memoria), sorted(lemez)
