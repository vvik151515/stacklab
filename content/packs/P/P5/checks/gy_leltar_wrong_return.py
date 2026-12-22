kod = "NB-12"


def szamjegyek(szoveg):
    darab = 0
    for karakter in szoveg:
        if karakter.isdecimal():
            darab += 1
        return darab


def ervenyes(szoveg, min_hossz=8):
    if len(szoveg) < min_hossz:
        return False
    return szamjegyek(szoveg) >= 4


print(kod, ervenyes(kod))
print("NB-2026-0042", ervenyes("NB-2026-0042"))
