def lanc(modell, kezdo, leghosszabb):
    szavak = [kezdo]
    while szavak[-1] in modell and len(szavak) < leghosszabb:
        szavak.append(list(modell[szavak[-1]])[0])
    return szavak
