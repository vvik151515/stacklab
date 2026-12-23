def cimek(halozat, hossz, kiosztva):
    darab = 2 ** (32 - hossz)
    szabad = sorted(set(range(halozat + 1, halozat + darab)).difference(kiosztva))
    return szabad, sorted({cim for cim in kiosztva if kiosztva.count(cim) > 1})
