def tanit(napok):
    modell = {}
    for ma, holnap in zip(napok, napok[1:]):
        folytatasok = modell.setdefault(ma, {})
        folytatasok[holnap] = folytatasok.get(holnap, 0) + 1
    return modell


def esely(modell, ma, holnap):
    folytatasok = modell.get(ma, {})
    return folytatasok[holnap] / sum(folytatasok.values()) if holnap in folytatasok else 0


def varhato(modell, ma, legalabb, legkevesebb=5):
    folytatasok = modell.get(ma, {})
    if sum(folytatasok.values()) <= legkevesebb:
        return None
    jelolt = [nap for nap in folytatasok if esely(modell, ma, nap) >= legalabb]
    return sorted(jelolt, key=lambda nap: -esely(modell, ma, nap))
