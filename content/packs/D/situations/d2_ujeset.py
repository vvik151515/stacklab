TITLE = "Melyik esetet vedd fel?"
CHAPTER = "D2"
OBJECTIVES = "D2.o4"

TASK = """
Egy csapatnak van néhány tesztesete, de sejtik, hogy gyenge a készlet. Írj egy `legjobb(esetek, jeloltek, rosszak)` függvényt.

- Az `esetek` és a `jeloltek` párok listája: bemenet és várt érték.
- A `rosszak` hibás függvények listája.

Az eredmény az a jelölt, amelyik a legtöbb olyan hibás függvényt leplezi le, amelyet a mostani esetek **még nem**. Holtversenynél a korábbi jelölt nyer. Ha egyik jelölt sem ad semmi újat, az eredmény `None`.

A program végén írd ki az eredményt, ha a jó függvény a kétszerezés, a rosszak pedig `[lambda n: n + 2, lambda n: n * n, lambda n: 0]`; az esetek: `$esetek`, a jelöltek: `$jeloltek`.
"""
SOLUTION = """
def legjobb(esetek, jeloltek, rosszak):
    maradt = [f for f in rosszak if all(f(be) == vart for be, vart in esetek)]
    nyertes, legtobb = None, 0
    for be, vart in jeloltek:
        uj = sum(1 for f in maradt if f(be) != vart)
        if uj > legtobb:
            nyertes, legtobb = (be, vart), uj
    return nyertes


print(legjobb($esetek, $jeloltek, [lambda n: n + 2, lambda n: n * n, lambda n: 0]))
"""
WHY = """
Először azt kell tudni, mi csúszik át **most**. Csak ezekhez érdemes új esetet keresni: ami már lebukott, azért nem jár pont.

A 2 a kétszerezésnél szerencsétlen választás: 2 + 2, 2 * 2 és a 2 négyzete is 4. Az ilyen „egybeesős” bemenet mindent jónak mutat. Ha egy próbaértéknél több szabály ugyanazt adja, válassz másikat.
"""
MISTAKES = [
    (
        "Azokat a hibás függvényeket is számolja, amelyeket a mostani esetek már lelepleztek.",
        """
def legjobb(esetek, jeloltek, rosszak):
    maradt = list(rosszak)
    nyertes, legtobb = None, 0
    for be, vart in jeloltek:
        uj = sum(1 for f in maradt if f(be) != vart)
        if uj > legtobb:
            nyertes, legtobb = (be, vart), uj
    return nyertes


print(legjobb($esetek, $jeloltek, [lambda n: n + 2, lambda n: n * n, lambda n: 0]))
""",
    ),
    (
        "Holtversenynél a későbbi jelöltet választja.",
        """
def legjobb(esetek, jeloltek, rosszak):
    maradt = [f for f in rosszak if all(f(be) == vart for be, vart in esetek)]
    nyertes, legtobb = None, 0
    for be, vart in jeloltek:
        uj = sum(1 for f in maradt if f(be) != vart)
        if uj and uj >= legtobb:
            nyertes, legtobb = (be, vart), uj
    return nyertes


print(legjobb($esetek, $jeloltek, [lambda n: n + 2, lambda n: n * n, lambda n: 0]))
""",
    ),
    (
        "Akkor is ad jelöltet, ha egyik sem lepleznek le semmi újat.",
        """
def legjobb(esetek, jeloltek, rosszak):
    maradt = [f for f in rosszak if all(f(be) == vart for be, vart in esetek)]
    nyertes, legtobb = None, -1
    for be, vart in jeloltek:
        uj = sum(1 for f in maradt if f(be) != vart)
        if uj > legtobb:
            nyertes, legtobb = (be, vart), uj
    return nyertes


print(legjobb($esetek, $jeloltek, [lambda n: n + 2, lambda n: n * n, lambda n: 0]))
""",
    ),
]


def make(rng):
    first = rng.choice([[(2, 4)], [(0, 0)], [(2, 4), (0, 0)]])
    pool = [(n, 2 * n) for n in (0, 1, 2, 3, 4, 5, 7, 10)]
    return {"esetek": first, "jeloltek": rng.sample(pool, 4)}


BAD = "[lambda n: n + 2, lambda n: n * n, lambda n: 0]"


def cases(rng, v):
    calls = [
        (v["esetek"], v["jeloltek"]),
        ([], [(2, 4), (0, 0), (3, 6)]),
        ([(1, 2)], [(2, 4), (0, 0)]),
        ([(2, 4)], [(0, 0), (1, 2), (3, 6)]),
        ([(0, 0)], [(2, 4), (5, 10)]),
        ([(0, 0), (2, 4)], [(5, 10)]),
        ([(3, 6)], []),
        ([(1, 2)], [(3, 6), (4, 8)]),
    ]
    return [{"call": f"legjobb({a!r}, {b!r}, {BAD})"} for a, b in calls]
