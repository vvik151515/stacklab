def teszt(rekesz):
    esetek = [
        (-1, None), (0, None), (1, "S"), (10, "S"), (15, "M"),
        (20, "M"), (25, "L"), (40, "L"), (41, None),
    ]
    for cm, vart in esetek:
        kapott = rekesz(cm)
        assert kapott == vart, f"{cm} cm: {vart} kellene, de {kapott} lett"


def rekesz(cm):
    if cm <= 0 or cm > 40:
        return None
    if cm <= 10:
        return "S"
    return "M" if cm <= 20 else "L"


teszt(rekesz)
print("rendben")
