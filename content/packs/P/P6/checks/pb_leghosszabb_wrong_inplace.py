def leghosszabbak(szavak, darab):
    szavak.sort(key=len, reverse=True)
    return szavak[:darab]
