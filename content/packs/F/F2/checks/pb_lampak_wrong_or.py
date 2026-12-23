def kapcsol(allapot, hely):
    return allapot | (1 << hely)


def hany_eg(allapot):
    return bin(allapot).count("1")
