def olvas(jegyek, alap):
    ertek = 0
    for jegy in jegyek:
        ertek = ertek * 2 + int(jegy)
    return ertek
