def cimek(halozat, hossz, kiosztva):
    darab = 2 ** (32 - hossz)
    szabad = sorted(set(range(halozat, halozat + darab)).difference(kiosztva))
    return szabad, sorted({cim for cim in kiosztva if kiosztva.count(cim) > 1})
