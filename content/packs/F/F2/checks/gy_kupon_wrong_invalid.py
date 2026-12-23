JEGYEK = "23456789ABCDEFGHJKLMNPQRSTUVWXYZ"


def kod(szam):
    jegyek = ""
    for _ in range(6):
        jegyek = JEGYEK[szam % 32] + jegyek
        szam //= 32
    return jegyek[:3] + "-" + jegyek[3:]


def sorszam(szoveg):
    ertek = 0
    for jegy in szoveg.replace("-", "").upper():
        if jegy not in JEGYEK:
            return None
        ertek = ertek * 32 + JEGYEK.index(jegy)
    return ertek
