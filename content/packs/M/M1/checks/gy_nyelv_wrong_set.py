MINTAK = {
    "magyar": "egy régi fából készült szék és egy kis agyag edény a gyűjteményből szép állapotban",
    "angol": "a small wooden chair and an old clay pot from the collection in the best condition",
}


def betuparok(szoveg):
    """A szavak szomszédos betűpárjai, szóhatárt jelölő aláhúzással."""
    parok = []
    for szo in szoveg.lower().split():
        jelolt = f"_{szo}_"
        parok.extend([a + b for a, b in zip(jelolt, jelolt[1:])])
    return parok


def arany(minta, szoveg):
    """A szöveg betűpárjainak mekkora része fordul elő a mintában?"""
    parok = set(betuparok(szoveg))
    if not parok:
        return 0
    ismert = set(betuparok(minta))
    return sum([par in ismert for par in parok]) / len(parok)


def nyelv(mintak, szoveg):
    """A legjobban illő nyelv neve, vagy ismeretlen."""
    legjobb = max(mintak, key=lambda nev: arany(mintak[nev], szoveg))
    return legjobb if arany(mintak[legjobb], szoveg) > 0 else "ismeretlen"


print(betuparok("Egy só"))
for cedula in ("kék edény", "the lost coin", "12"):
    print(cedula, "->", nyelv(MINTAK, cedula))
