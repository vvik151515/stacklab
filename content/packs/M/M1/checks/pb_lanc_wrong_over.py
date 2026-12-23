def lanc(modell, kezdo, leghosszabb):
    szavak = [kezdo]
    while szavak[-1] in modell and len(szavak) <= leghosszabb:
        folytatasok = modell[szavak[-1]]
        szavak.append(max(folytatasok, key=lambda szo: folytatasok[szo]))
    return szavak
