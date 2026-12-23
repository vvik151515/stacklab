import unicodedata


def szamol(mondatok):
    darabszam = {}
    for mondat in mondatok:
        bontott = unicodedata.normalize("NFD", mondat)
        sima = "".join(k for k in bontott if not unicodedata.combining(k))
        for darab in sima.lower().split():
            darabszam[darab] = darabszam.get(darab, 0) + 1
    return darabszam
