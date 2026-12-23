def jegyar(kor):
    if kor >= 65:
        ar = 1800
    elif kor >= 18:
        ar = 3200
    elif kor >= 6:
        ar = 1500
    else:
        ar = 0
    return ar
