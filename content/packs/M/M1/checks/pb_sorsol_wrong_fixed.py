import random

NAPOK = {"napos": 20, "esős": 9, "jégeső": 1}


def idojaras():
    return random.choices(list(NAPOK), weights=[20, 9, 1][: len(NAPOK)])[0]


random.seed(1)
print([idojaras() for _ in range(6)])
