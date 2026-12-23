def kapcsol(allapot, hely):
    return allapot ^ 2**hely


def hany_eg(allapot):
    return bin(allapot).count("1")
