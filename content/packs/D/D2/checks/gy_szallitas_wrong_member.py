def teszt(dij):
    esetek = [
        (0, False, 0),
        (1, False, 1490),
        (7000, False, 1490),
        (9999, False, 1490),
        (10000, False, 0),
        (0, True, 0),
        (3000, True, 1490),
        (5000, True, 0),
    ]
    for osszeg, torzs, vart in esetek:
        kapott = dij(osszeg, torzs)
        assert kapott == vart, f"{osszeg} Ft, törzsvásárló: {torzs}: {vart} kellene, de {kapott} lett"


def dij(osszeg, torzs):
    hatar = 5000 if torzs else 10000
    if osszeg == 0 or osszeg >= hatar:
        return 0
    return 1490


teszt(dij)
print("rendben")
