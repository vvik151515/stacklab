def teszt(kodba, vissza):
    assert kodba((255, 128, 64)) == "FF8040"
    assert vissza(kodba((200, 100, 50))) == (200, 100, 50)


def kodba(szin):
    voros, zold, kek = szin
    return f"{voros:02X}{zold:02X}{kek:02X}"


def vissza(kod):
    return int(kod[0:2], 16), int(kod[2:4], 16), int(kod[4:6], 16)


teszt(kodba, vissza)
print("rendben")
