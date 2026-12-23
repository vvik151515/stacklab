TITLE = "Soha nem jár a garázsban a lift?"
CHAPTER = "F2"
OBJECTIVES = "F2.o3"
KIND = "debug"

TASK = """
Egy társasház liftje minden megállásnál egy bájtot ír a naplóba: melyik szinten állt meg. A földszint a 0, fölötte 1, 2, 3 és így tovább, a mélygarázs szintjei −1, −2, −3. A bájt előjeles, kettes komplemensben, de a naplót olvasó program előjel nélküli számokat kap.

A program szerint a lift soha nem járt a −1. szinten, a földszinten viszont gyanúsan sokszor. A legmélyebb szintre pedig mindig 0-t vagy nagyobbat mond. Két hiba van benne, függvényenként egy:

- a `szintek(naplo)` a bájtokból a valódi szintek listáját adja;
- a `legmelyebb(naplo)` a legalsó szintet adja, ahol a lift járt. A napló nem üres.
"""
STARTER = """
def szintek(naplo):
    eredmeny = []
    for bajt in naplo:
        if bajt >= 128:
            eredmeny.append(bajt - 255)
        else:
            eredmeny.append(bajt)
    return eredmeny


def legmelyebb(naplo):
    return min(naplo)


print(szintek($naplo))
print(legmelyebb($naplo))
"""
SOLUTION = """
def szintek(naplo):
    eredmeny = []
    for bajt in naplo:
        if bajt >= 128:
            eredmeny.append(bajt - 256)
        else:
            eredmeny.append(bajt)
    return eredmeny


def legmelyebb(naplo):
    return min(szintek(naplo))


print(szintek($naplo))
print(legmelyebb($naplo))
"""
WHY = """
A −1 bájtja csupa egyes, előjel nélkül olvasva 255. A két olvasat között 256 a különbség, mert ennyi értéke van egy bájtnak; a 255 csak a legnagyobb közülük. A 255-öt levonó program a −1-ből 0-t csinált: innen a sok földszint.

A második hiba más fajta: a függvény a **nyers** bájtokat hasonlította össze. Előjel nélkül a garázs számai a legnagyobbak, ezért a `min` soha nem őket találta meg. Előbb értelmezni kell az adatot, és csak utána keresni benne.
"""
MISTAKES = [
    (
        "Az átszámítás jó, de a legmélyebb szintet még mindig a nyers bájtokból keresed, ahol a garázs száma a legnagyobb.",
        """
def szintek(naplo):
    return [bajt - 256 if bajt >= 128 else bajt for bajt in naplo]


def legmelyebb(naplo):
    return min(naplo)


print(szintek($naplo))
print(legmelyebb($naplo))
""",
    ),
    (
        "Fordítva vontad ki: így a garázs szintjei pozitívak lettek, és összekeverednek az emeletekkel.",
        """
def szintek(naplo):
    return [256 - bajt if bajt >= 128 else bajt for bajt in naplo]


def legmelyebb(naplo):
    return min(szintek(naplo))


print(szintek($naplo))
print(legmelyebb($naplo))
""",
    ),
    (
        "A legmélyebb szint már a jó listából jön, de az átszámítás még mindig eggyel téved.",
        """
def szintek(naplo):
    return [bajt - 255 if bajt >= 128 else bajt for bajt in naplo]


def legmelyebb(naplo):
    return min(szintek(naplo))


print(szintek($naplo))
print(legmelyebb($naplo))
""",
    ),
]


def make(rng):
    floors = [255, 0, rng.randint(1, 9), 256 - rng.randint(2, 3), rng.randint(1, 9)]
    rng.shuffle(floors)
    return {"naplo": floors}


def cases(rng, v):
    groups = [v["naplo"], [0], [255], [3, 7, 5], [254, 253, 255, rng.randint(1, 12)], [127, 128]]
    return [{"call": f"{name}({g!r})"} for g in groups for name in ("szintek", "legmelyebb")]
