def beolvas(szoveg):
    if not szoveg:
        return []
    eredmeny = []
    for resz in szoveg.split(";"):
        nev, lemez, *tobbi = resz.split(":")
        eredmeny.append((nev, int(lemez), int(tobbi[0]) if tobbi else 0))
    return eredmeny


def legtelibbek(szerverek, darab=2):
    return sorted(szerverek, key=lambda sz: (-(sz[1] + sz[2]), sz[0]))[:darab]


def jelentes(szerverek):
    return ", ".join([f"{sz[0]} {max(sz[1], sz[2])}%" for sz in szerverek])
