def leltar(sorok):
    """Név -> {"szerep": ..., "lemez": ...} szótár."""
    eredmeny = {}
    adat = {}
    for nev, szerep, lemez in sorok:
        adat["szerep"] = szerep
        adat["lemez"] = lemez
        eredmeny[nev] = adat
    return eredmeny


def szerepek(gepek):
    """Szerepkör -> hány gépnek ez a szerepe."""
    darab = {}
    for adat in gepek.values():
        darab[adat["szerep"]] = darab.get(adat["szerep"], 0) + 1
    return darab


sorok = [("web01", "web", 73), ("web02", "web", 41), ("db01", "adatbázis", 91)]
gepek = leltar(sorok)
print(gepek)
print(szerepek(gepek))
