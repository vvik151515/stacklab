def teszt(kodba, vissza):
    parok = [((255, 128, 0), "FF8000"), ((1, 2, 3), "010203"), ((0, 0, 0), "000000")]
    for szin, kod in parok:
        assert kodba(szin) == kod
        assert vissza(kod) == szin


def kodba(szin):
    voros, zold, kek = szin
    return f"{voros:02X}{zold:02X}{kek:02X}"


def vissza(kod):
    return int(kod[0:2], 16), int(kod[2:4], 16), int(kod[4:6], 16)


teszt(kodba, vissza)
print("rendben")
