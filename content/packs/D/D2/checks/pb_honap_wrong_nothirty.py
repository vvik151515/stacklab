def teszt(napok):
    assert napok(2) == 28
    assert napok(8) == 31


def napok(honap):
    if honap == 2:
        return 28
    return 30 if honap in [4, 6, 9, 11] else 31


teszt(napok)
