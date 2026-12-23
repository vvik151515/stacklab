import unicodedata


def szamol(mondatok):
    darabszam = {}
    for mondat in mondatok:
        for szo in mondat.split():
            szo = unicodedata.normalize("NFD", szo.lower())
            darabszam[szo] = darabszam.get(szo, 0) + 1
    return darabszam
