def leghosszabbak(szavak, darab):
    return list(reversed(sorted(szavak, key=len)))[:darab]
