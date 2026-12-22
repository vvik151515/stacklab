def leltar(sorok):
    """Név -> {"szerep": ..., "lemez": ...} szótár."""
    eredmeny = {}
    for nev, szerep, lemez in sorok:
        eredmeny[nev] = {"szerep": szerep, "lemez": lemez}
    return eredmeny


def szerepek(gepek):
    """Szerepkör -> hány gépnek ez a szerepe."""
    darab = {}
    for adat in gepek.values():
        darab[adat["szerep"]] = 1
    return darab


sorok = [("web01", "web", 73), ("web02", "web", 41), ("db01", "adatbázis", 91)]
gepek = leltar(sorok)
print(gepek)
print(szerepek(gepek))
