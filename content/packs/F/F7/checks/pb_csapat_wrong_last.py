import random


def csapatok(nevek, letszam):
    kevert = random.sample(nevek, len(nevek))
    return [kevert[k * letszam : (k + 1) * letszam] for k in range(len(nevek) // letszam)]
