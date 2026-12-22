TITLE = "Megéri a második kemence?"
CHAPTER = "F1"
OBJECTIVES = "F1.o6"

TASK = """
Egy pékségben a kenyér több állomáson halad végig, mindegyiken egyszerre folyik a munka. Megmérték, hány kenyérrel végeznek óránként: `$allomasok`. A tulajdonos a leglassabb állomásra venne még egy, ugyanolyan gépet, amelytől ott **kétszer annyi** kenyér készülne el.

Írj egy `bovites(allomasok)` függvényt, amely egy tuple-t ad vissza három elemmel: a leglassabb állomás neve, hány kenyér készül most óránként, és mennyi készülne a bővítés után. A kapott szótár nem változhat meg. Két állomás mindig van, és a leglassabb egyértelmű.

A program végén írd ki az eredményt a mért adatokra.
"""
SOLUTION = """
def bovites(allomasok):
    leglassabb = min(allomasok, key=lambda nev: allomasok[nev])
    most = allomasok[leglassabb]
    tobbi = [db for nev, db in allomasok.items() if nev != leglassabb]
    return leglassabb, most, min(2 * most, min(tobbi))


print(bovites($allomasok))
"""
WHY = """
A sor annyit teljesít, amennyit a leglassabb állomása: ez a szűk keresztmetszet. Ha azt megduplázzuk, a korlát átkerülhet a következő leglassabbra, ezért a bővítés utáni teljesítmény a kétszeres érték és a többi állomás minimuma közül a **kisebb**.

Vásárlás előtt mindig ezt a második számot érdemes kiszámolni. Ha alig nagyobb a mostaninál, a gép ára nem térül meg.
"""
MISTAKES = [
    (
        "A bővítés utáni érték a mostani kétszerese, pedig a következő leglassabb állomás már nem biztos, hogy bírja.",
        """
def bovites(allomasok):
    leglassabb = min(allomasok, key=lambda nev: allomasok[nev])
    most = allomasok[leglassabb]
    return leglassabb, most, 2 * most

print(bovites($allomasok))
""",
    ),
    (
        "A legnagyobb számot kerested. Az óránkénti darabszámnál a **kisebb** szám jelenti a lassabb állomást.",
        """
def bovites(allomasok):
    leglassabb = max(allomasok, key=lambda nev: allomasok[nev])
    most = allomasok[leglassabb]
    tobbi = [db for nev, db in allomasok.items() if nev != leglassabb]
    return leglassabb, most, min(2 * most, min(tobbi))

print(bovites($allomasok))
""",
    ),
    (
        "A bővítés után mindig a második leglassabb állomás értékét adod, akkor is, ha a megduplázott gép még mindig lassabb nála.",
        """
def bovites(allomasok):
    leglassabb = min(allomasok, key=lambda nev: allomasok[nev])
    most = allomasok[leglassabb]
    tobbi = [db for nev, db in allomasok.items() if nev != leglassabb]
    return leglassabb, most, min(tobbi)

print(bovites($allomasok))
""",
    ),
]


def make(rng):
    slow = rng.randint(40, 60)
    return {
        "allomasok": {
            "dagasztás": slow * 2 + rng.randint(5, 40),
            "formázás": slow + rng.randint(5, 30),
            "sütés": slow,
            "csomagolás": slow * 3 + rng.randint(0, 20),
        }
    }


def cases(rng, v):
    n = rng.randint(20, 40)
    groups = [
        v["allomasok"],
        {"kelesztés": n, "sütés": n * 5},
        {"sütés": n + 1, "kelesztés": n, "szeletelés": n * 3},
        {"sütés": n, "kelesztés": n * 2},
    ]
    return [{"call": f"(lambda a: (bovites(a), a))({g})"} for g in groups]
