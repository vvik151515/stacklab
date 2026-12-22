def riasztas(napok):
    """A hőségriasztás foka, 0-tól 3-ig."""
    def harom_egymas_utan(hatar):
        sor = 0
        for fok in napok:
            sor = sor + 1 if fok >= hatar else 0
            if sor == 3:
                return True
        return False

    if harom_egymas_utan(27):
        return 3
    if harom_egymas_utan(25):
        return 2
    return 1 if any(fok >= 25 for fok in napok) else 0

def teszt(riasztas):
    esetek = [
        ([24, 24, 24], 0, "minden nap a határ alatt"),
        ([20, 25, 20], 1, "egy nap éppen a határon"),
        ([25, 25, 20], 1, "csak két meleg nap"),
        ([25, 25, 20, 25], 1, "három meleg nap, de megszakítva"),
        ([25, 25, 25], 2, "három nap éppen a határon"),
        ([26, 26, 26, 26], 2, "négy nap is legalább három"),
        ([27, 27, 26], 2, "27 fok csak két napig"),
        ([27, 27, 27], 3, "három nap a felső határon"),
        ([20, 28, 28, 28, 20], 3, "a hőhullám a hét közepén"),
        ([30, 30, 20, 30], 1, "nagyon meleg, de megszakítva"),
    ]
    for napok, vart, miert in esetek:
        kapott = riasztas(napok)
        assert kapott == vart, f"{miert}: {vart} kellene, de {kapott} lett ({napok})"

teszt(riasztas)
print("rendben")
