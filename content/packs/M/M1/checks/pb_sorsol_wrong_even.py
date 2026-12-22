import random

NAPOK = {"napos": 20, "esős": 9, "jégeső": 1}


def idojaras():
    return random.choice(list(NAPOK))


random.seed(1)
print([idojaras() for _ in range(6)])
