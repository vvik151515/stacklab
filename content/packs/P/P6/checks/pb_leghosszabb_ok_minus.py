def leghosszabbak(szavak, darab):
    sorrend = sorted(szavak, key=lambda szo: -len(szo))
    return sorrend[:darab]
