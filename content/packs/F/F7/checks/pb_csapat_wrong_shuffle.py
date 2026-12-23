import random


def csapatok(nevek, letszam):
    random.shuffle(nevek)
    return [nevek[k : k + letszam] for k in range(0, len(nevek), letszam)]
