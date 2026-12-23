JEGYEK = "23456789ABCDEFGHJKLMNPQRSTUVWXYZ"


def kod(szam):
    jegyek = ""
    for _ in range(6):
        jegyek = JEGYEK[szam % 16] + jegyek
        szam //= 16
    return jegyek[:3] + "-" + jegyek[3:]


def sorszam(szoveg):
    szoveg = szoveg.replace("-", "").upper()
    if len(szoveg) != 6:
        return None
    ertek = 0
    for jegy in szoveg:
        if jegy not in JEGYEK:
            return None
        ertek = ertek * 16 + JEGYEK.index(jegy)
    return ertek
