def futtat(memoria):
    """Végrehajtja a programot egy másolaton, és a kiírt számok listáját adja vissza."""
    memoria = list(memoria)
    kimenet = []
    regiszter = 0
    szamlalo = 0
    while True:
        muvelet, cim = memoria[szamlalo]
        szamlalo += 1
        if muvelet == "TOLT":
            regiszter = memoria[cim]
        elif muvelet == "HOZZAAD":
            regiszter += memoria[cim]
        elif muvelet == "TAROL":
            memoria[cim] = regiszter
        elif muvelet == "UGRIK" and memoria[13] != 1:
            szamlalo = cim
        elif muvelet == "KIIR":
            kimenet.append(regiszter)
        elif muvelet == "ALLJ":
            return kimenet


osszeg = [
    ("TOLT", 14),  # 0-1: a számláló a kezdőértéket kapja
    ("TAROL", 13),
    ("TOLT", 12),  # 2: itt kezdődik a ciklus
    ("HOZZAAD", 13),
    ("TAROL", 12),
    ("TOLT", 13),
    ("HOZZAAD", 15),
    ("TAROL", 13),
    ("UGRIK", 2),
    ("TOLT", 12),
    ("KIIR", 0),
    ("ALLJ", 0),
    0,  # 12: összeg
    0,  # 13: számláló
    3,  # 14: kezdőérték
    -1,  # 15
]
print(futtat(osszeg))
print(futtat(osszeg))
