def leghosszabbak(szavak, darab):
    return sorted(szavak, key=len, reverse=True)[:darab]
