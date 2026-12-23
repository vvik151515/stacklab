def kapcsol(allapot, hely):
    return allapot ^ (1 << hely)


def hany_eg(allapot):
    darab = 0
    for hely in range(7):
        darab += (allapot >> hely) & 1
    return darab
