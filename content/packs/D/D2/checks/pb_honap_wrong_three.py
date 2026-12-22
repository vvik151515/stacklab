def teszt(napok):
    assert napok(1) == 31, f"január: 31 kellene, de {napok(1)} lett"
    assert napok(2) == 28, f"február: 28 kellene, de {napok(2)} lett"
    assert napok(4) == 30, f"április: 30 kellene, de {napok(4)} lett"


def napok(honap):
    if honap == 2:
        return 28
    return 30 if honap in [4, 6, 9, 11] else 31


teszt(napok)
print("rendben")
