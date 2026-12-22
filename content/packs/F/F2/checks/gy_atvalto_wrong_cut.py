JEGYEK = "0123456789ABCDEF"


def szamba(szoveg, alap):
    """A szöveg értéke a megadott alapú számrendszerben, vagy None."""
    if not szoveg:
        return None
    ertek = 0
    for jegy in szoveg.upper():
        if jegy not in JEGYEK[:alap]:
            return None
        ertek = ertek * alap + JEGYEK.index(jegy)
    return ertek


def szovegbe(szam, alap, hossz):
    """A szám felírva, legalább hossz jeggyel."""
    eredmeny = ""
    while szam > 0:
        eredmeny = JEGYEK[szam % alap] + eredmeny
        szam //= alap
    return ("0" * hossz + eredmeny)[-hossz:] if hossz else eredmeny or "0"


print(szamba("c8", 16), szamba("11001000", 2), szamba("12", 2))
print(szovegbe(200, 2, 8), szovegbe(5, 16, 2))
