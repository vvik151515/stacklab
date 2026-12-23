def jegyar(kor):
    if kor < 18:
        return 1500
    if kor < 6:
        return 0
    if kor >= 65:
        return 1800
    return 3200
