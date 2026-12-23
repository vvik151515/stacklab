import random


def csapatok(nevek, letszam):
    kevert = nevek.copy()
    random.shuffle(kevert)
    eredmeny = []
    while kevert:
        eredmeny.append(kevert[:letszam])
        kevert = kevert[letszam:]
    return eredmeny
