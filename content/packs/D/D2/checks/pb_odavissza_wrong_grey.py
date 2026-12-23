def teszt(kodba, vissza):
    assert kodba((255, 255, 255)) == "FFFFFF"
    for szin in [(0, 0, 0), (7, 7, 7), (255, 255, 255)]:
        assert vissza(kodba(szin)) == szin


def kodba(szin):
    voros, zold, kek = szin
    return f"{voros:02X}{zold:02X}{kek:02X}"


def vissza(kod):
    return int(kod[0:2], 16), int(kod[2:4], 16), int(kod[4:6], 16)


teszt(kodba, vissza)
print("rendben")
