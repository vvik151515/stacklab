def teszt(rekesz):
    esetek = [
        (-1, "hibás adat"),
        (0, "hibás adat"),
        (1, "S"),
        (10, "S"),
        (11, "M"),
        (20, "M"),
        (21, "L"),
        (40, "L"),
        (41, "XL"),
        (55, "XL"),
        (90, None),
    ]
    for cm, vart in esetek:
        kapott = rekesz(cm)
        assert kapott == vart, f"{cm} cm: {vart} kellene, de {kapott} lett"


def rekesz(cm):
    if cm <= 0:
        return "hibás adat"
    for hatar, betu in [(10, "S"), (20, "M"), (40, "L"), (60, "XL")]:
        if cm <= hatar:
            return betu
    return None


teszt(rekesz)
print("rendben")
