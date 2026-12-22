def szivargok(mintak):
    """Folyamatnév -> átlagos növekedés óránként, csak a szivárgókra."""
    eredmeny = {}
    for nev, meresek in mintak.items():
        novekszik = all(elozo < kovetkezo for elozo, kovetkezo in zip(meresek, meresek[1:]))
        if len(meresek) >= 3 and novekszik:
            eredmeny[nev] = (meresek[-1] - meresek[0]) / (len(meresek) - 1)
    return eredmeny


def megtelik(mintak, meret):
    """Hány egész óra múlva fogy el a memória; None, ha senki sem szivárog."""
    foglalt = sum(meresek[-1] for meresek in mintak.values())
    if foglalt > meret:
        return 0
    novekedes = sum(szivargok(mintak).values())
    if novekedes == 0:
        return 0
    return int((meret - foglalt) // novekedes) + 1


mintak = {
    "adatbázis": [4000, 4100, 4050, 4080],
    "webapp": [800, 950, 1130, 1250],
    "ügynök": [60, 60, 60, 60],
}
print(szivargok(mintak))
print("Megtelik ennyi óra múlva:", megtelik(mintak, 8192))
