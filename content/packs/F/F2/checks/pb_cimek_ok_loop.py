def cimek(halozat, hossz, kiosztva):
    szabad = []
    utkozo = []
    for cim in range(halozat + 1, halozat + 2 ** (32 - hossz) - 1):
        db = kiosztva.count(cim)
        if db == 0:
            szabad.append(cim)
        elif db > 1:
            utkozo.append(cim)
    return szabad, utkozo
