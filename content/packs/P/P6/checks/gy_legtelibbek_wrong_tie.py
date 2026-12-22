def beolvas(szoveg):
    if not szoveg:
        return []
    eredmeny = []
    for resz in szoveg.split(";"):
        nev, szazalek = resz.split(":")
        eredmeny.append((nev, int(szazalek)))
    return eredmeny


def legtelibbek(szerverek, darab=2):
    return sorted(szerverek, key=lambda sz: (sz[1], sz[0]), reverse=True)[:darab]


def jelentes(szerverek):
    return ", ".join([f"{nev} {szazalek}%" for nev, szazalek in szerverek])


print(jelentes(legtelibbek(beolvas("web01:73;db01:91;mail01:40"))))
