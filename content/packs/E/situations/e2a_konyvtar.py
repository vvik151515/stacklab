TITLE = "A polc, amelyik önmagát rövidíti"
CHAPTER = "E2a"
OBJECTIVES = "E2a.o2"
KIND = "debug"

TASK = """
Egy könyvtárnak ez a kérés ment el: *„Írj `bent(polc, kint)` függvényt: add vissza új listában azokat a könyveket a polcról, amelyek nincsenek kikölcsönözve, az eredeti sorrendben. A polc listája ne változzon.”*

A kapott magyarázat: *„A függvény végigmegy a polcon, kihagyja a kikölcsönzött könyveket, és az eredeti listát nem módosítja.”*

Olvasd el a kódot, vidd végig a saját bemeneteden, és javítsd ki, hogy a **kérésnek** feleljen meg. A program a(z) `$polc` polcra és a `$kint` kikölcsönzött könyvekre írja ki az eredményt, utána pedig a polcot.
"""
STARTER = """
def bent(polc, kint):
    for konyv in polc:
        if konyv in kint:
            polc.remove(konyv)
    return polc


polc = $polc
print(bent(polc, $kint))
print(polc)
"""
SOLUTION = """
def bent(polc, kint):
    maradt = []
    for konyv in polc:
        if konyv not in kint:
            maradt.append(konyv)
    return maradt


polc = $polc
print(bent(polc, $kint))
print(polc)
"""
WHY = """
Két hiba van, és egyetlen sor okozza mindkettőt. A `remove` a hívó listájából töröl, tehát a magyarázat második fele hamis. Közben a lista rövidül, a ciklus viszont a következő **helyre** lép, ezért minden törlés után átugrik egy könyvet: két szomszédos kikölcsönzött könyvből a második bent marad.

A `remove` ráadásul mindig az első egyező könyvet törli. Új lista építésénél egyik gond sem fordulhat elő.
"""
MISTAKES = [
    (
        "A polc másolatán megy végig, de továbbra is az eredetiből töröl: a hívó polca megváltozik.",
        """
def bent(polc, kint):
    for konyv in list(polc):
        if konyv in kint:
            polc.remove(konyv)
    return polc


polc = $polc
print(bent(polc, $kint))
print(polc)
""",
    ),
    (
        "Másolatot készít, de azon járva töröl belőle, így a szomszédos könyvet átugorja.",
        """
def bent(polc, kint):
    maradt = list(polc)
    for konyv in maradt:
        if konyv in kint:
            maradt.remove(konyv)
    return maradt


polc = $polc
print(bent(polc, $kint))
print(polc)
""",
    ),
    (
        "Halmazzal számol, ezért elvész a sorrend és a több példány.",
        """
def bent(polc, kint):
    maradt = []
    for konyv in polc:
        if konyv not in kint:
            maradt.append(konyv)
    return sorted(set(maradt))


polc = $polc
print(bent(polc, $kint))
print(polc)
""",
    ),
]


BOOKS = ["Tüskevár", "Abigél", "Momo", "Dűne", "Rege", "Csutak", "Bambi", "Kincskereső"]


def make(rng):
    shelf = rng.sample(BOOKS, 5)
    i = rng.randint(0, 3)
    return {"polc": shelf, "kint": shelf[i : i + 2]}


def cases(rng, v):
    rows = [(v["polc"], v["kint"]), (["B", "A", "C"], []), (["A", "B"], ["A", "B"]), (["C", "A", "C", "B"], ["A"])]
    rows += [([], ["A"]), (["B", "A", "A", "A", "C"], ["A"])]
    return [{"call": f"(lambda p: (bent(p, {k!r}), p))({p!r})"} for p, k in rows]
