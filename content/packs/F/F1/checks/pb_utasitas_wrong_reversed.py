def futtat(program):
    kimenet = []
    regiszter = 0
    for muvelet, adat in program:
        if muvelet == "TOLT":
            regiszter = adat
        elif muvelet == "HOZZAAD":
            regiszter = regiszter + adat
        elif muvelet == "KIVON":
            regiszter = adat - regiszter
        elif muvelet == "TOROL":
            regiszter = 0
        elif muvelet == "KIIR":
            kimenet.append(regiszter)
    return kimenet
