import random


def csapatok(nevek, letszam):
    return [random.sample(nevek, min(letszam, len(nevek))) for _ in range(0, len(nevek), letszam)]
