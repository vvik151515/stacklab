import collections


def kiad(kint, eszkoz, ember):
    """Kiadja az eszközt, ha bent van; a kiírandó sort adja vissza."""
    if eszkoz in kint:
        return f"FOGLALT {eszkoz}: {kint[eszkoz]}"
    kint[eszkoz] = ember
    return f"KIADVA {eszkoz}: {ember}"


def visszavesz(kint, eszkoz):
    """Visszaveszi az eszközt, ha kint van."""
    if eszkoz not in kint:
        return f"NINCS KINT {eszkoz}"
    return f"VISSZA {eszkoz}: {kint.pop(eszkoz)}"


def lista(kint):
    """A kint lévő eszközök, soronként egy."""
    if not kint:
        return "Minden eszköz bent van."
    return "\n".join([f"{eszkoz}: {kint[eszkoz]}" for eszkoz in sorted(kint)])


def emberek(kint):
    """Kinél hány eszköz van, a legtöbbel kezdve."""
    darab = collections.Counter(kint.values())
    parok = sorted(darab.items(), key=lambda par: (-par[1], par[0]))
    return "\n".join([f"{ember} - {db} db" for ember, db in parok]) or "Minden eszköz bent van."


kint = {}  # eszköz -> akinél van
kiadasok = 0

while True:
    sor = input("> ").strip()
    if not sor:
        break
    reszek = sor.split(" ", 2)
    parancs = reszek[0]
    if parancs == "ki" and len(reszek) == 3:
        valasz = kiad(kint, reszek[1], reszek[2].strip())
        if valasz.startswith("KIADVA"):
            kiadasok += 1
    elif parancs == "vissza" and len(reszek) == 2:
        valasz = visszavesz(kint, reszek[1])
    elif sor == "lista":
        valasz = lista(kint)
    elif sor == "emberek":
        valasz = emberek(kint)
    else:
        valasz = f"Nem értem: {sor}"
    print(valasz)

print("Kiadások összesen:", len(kint))
print("Kint maradt:", len(kint))
