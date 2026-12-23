def futtat(program):
    kimenet = []
    regiszter = 0
    for muvelet, adat in program:
        if muvelet in ("TOLT", "TOROL"):
            regiszter = adat
        elif muvelet == "HOZZAAD":
            regiszter = regiszter + adat
        elif muvelet == "KIVON":
            regiszter = regiszter - adat
        elif muvelet == "KIIR":
            kimenet.append(regiszter)
    return kimenet
