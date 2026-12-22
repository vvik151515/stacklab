def ar(kor, tag=False):
    if kor < 6 and not tag:
        return 0
    if tag and kor >= 65:
        return 900
    if tag:
        return 1800
    return 2400


print(ar(30), ar(30, True), ar(5), ar(65, True))
