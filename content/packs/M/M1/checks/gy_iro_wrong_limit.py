import random

ETLAP = {
    "<": {"rántott": 8, "spenótos": 1},
    "rántott": {"sajt": 4, "hús": 4},
    "spenótos": {"tészta": 1},
    "sajt": {"és": 3, ".": 1},
    "hús": {"és": 3, ".": 1},
    "tészta": {".": 1},
    "és": {"rántott": 1},
}


def valaszt(folytatasok):
    """Egy folytatás, a gyakoriságok arányában."""
    return random.choices(list(folytatasok), weights=list(folytatasok.values()))[0]


def nev(modell, leghosszabb):
    """Egy fogás darabjai a pontig, legfeljebb ennyi darab."""
    darabok = []
    elozo = "<"
    while elozo != "." and len(darabok) <= leghosszabb:
        elozo = valaszt(modell[elozo])
        darabok.append(elozo)
    return darabok


random.seed(4)
for _ in range(4):
    print(" ".join(nev(ETLAP, 6)))
