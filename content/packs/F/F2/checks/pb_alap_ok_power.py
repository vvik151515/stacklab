def olvas(jegyek, alap):
    ertek = 0
    hely = 1
    for jegy in reversed(jegyek):
        ertek += int(jegy) * hely
        hely *= alap
    return ertek
