def szamol(mondatok):
    darabszam = {}
    for mondat in mondatok:
        for darab in mondat.lower().replace("e\u0301", "é").split():
            darabszam[darab] = darabszam.get(darab, 0) + 1
    return darabszam
