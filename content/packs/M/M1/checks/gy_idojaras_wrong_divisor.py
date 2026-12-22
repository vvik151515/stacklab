def tanit(napok):
    """Nap -> {következő nap: hányszor}."""
    modell = {}
    for ma, holnap in zip(napok, napok[1:]):
        folytatasok = modell.setdefault(ma, {})
        folytatasok[holnap] = folytatasok.get(holnap, 0) + 1
    return modell


def esely(modell, ma, holnap):
    """A holnapi idő esélye 0 és 1 között."""
    folytatasok = modell.get(ma, {})
    if holnap not in folytatasok:
        return 0
    return folytatasok[holnap] / sum([sor.get(holnap, 0) for sor in modell.values()])


def varhato(modell, ma, legalabb):
    """A legalább ilyen esélyű folytatások, a legesélyesebb elöl."""
    jelolt = [nap for nap in modell.get(ma, {}) if esely(modell, ma, nap) >= legalabb]
    return sorted(jelolt, key=lambda nap: -esely(modell, ma, nap))


napok = ["napos", "napos", "esős", "esős", "napos", "esős", "felhős", "napos", "napos", "esős", "esős"]
modell = tanit(napok)
print(modell)
print(esely(modell, "esős", "napos"))
print(varhato(modell, "esős", 0.25))
