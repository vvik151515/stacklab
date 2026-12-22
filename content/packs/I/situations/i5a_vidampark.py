TITLE = "Fel lehet ülni?"
CHAPTER = "I5a"
OBJECTIVES = "I5a.o2"
KIND = "debug"

TASK = """
Egy vidámpark hullámvasútjánál ez a tábla áll:

> *Riders must be at least $also cm and no more than $felso cm tall. Riders under $kor years must be accompanied by an adult, unless they are taller than $magas cm.*

A beengedő program `felulhet(magassag, kor, felnottel)` függvénye három helyen félreérti a táblát. Javítsd ki. A függvény `True`, ha a vendég felülhet. (*Accompanied by*: … kíséretében.)
"""
STARTER = """
def felulhet(magassag, kor, felnottel):
    if not $also < magassag <= $felso:
        return False
    if kor <= $kor and magassag > $magas:
        return felnottel
    return True


for vendeg in $vendegek:
    print(vendeg, felulhet(*vendeg))
"""
SOLUTION = """
def felulhet(magassag, kor, felnottel):
    if not $also <= magassag <= $felso:
        return False
    if kor < $kor and not magassag > $magas:
        return felnottel
    return True


for vendeg in $vendegek:
    print(vendeg, felulhet(*vendeg))
"""
WHY = """
- *at least* a határt is tartalmazza, tehát az alsó határ `<=`;
- *under* nem tartalmazza: aki pontosan ennyi éves, annak már nem kell kísérő;
- az *unless* tagadás: a kísérő **akkor nem** kell, ha a gyerek magasabb a megadottnál.

A *no more than* jól volt lefordítva. Hibakeresésnél az is eredmény, ha egy feltételről kiderül, hogy rendben van: ahhoz utána nem kell visszatérni.
"""
MISTAKES = [
    (
        "Az alsó határt javította, de az unless még mindig fordítva működik.",
        """
def felulhet(magassag, kor, felnottel):
    if not $also <= magassag <= $felso:
        return False
    if kor < $kor and magassag > $magas:
        return felnottel
    return True

for vendeg in $vendegek:
    print(vendeg, felulhet(*vendeg))
""",
    ),
    (
        "Az under szót a határral együtt értette, így a pontosan ennyi éves gyerektől is kísérőt kér.",
        """
def felulhet(magassag, kor, felnottel):
    if not $also <= magassag <= $felso:
        return False
    if kor <= $kor and not magassag > $magas:
        return felnottel
    return True

for vendeg in $vendegek:
    print(vendeg, felulhet(*vendeg))
""",
    ),
    (
        "Az alsó határon álló vendéget kizárja, pedig az at least a határt is megengedi.",
        """
def felulhet(magassag, kor, felnottel):
    if not $also < magassag <= $felso:
        return False
    if kor < $kor and not magassag > $magas:
        return felnottel
    return True

for vendeg in $vendegek:
    print(vendeg, felulhet(*vendeg))
""",
    ),
]


def make(rng):
    low = rng.choice([110, 115, 120, 125])
    tall = low + rng.choice([20, 25, 30])
    high = rng.choice([195, 198, 200, 205])
    age = rng.choice([10, 12, 14])
    guests = [(low, age - 2, True), (tall + 1, age - 1, False), (tall, age - 1, False), (tall - 3, age, False)]
    rng.shuffle(guests)
    return {"also": low, "felso": high, "kor": age, "magas": tall, "vendegek": guests}


def cases(rng, v):
    low, high, age, tall = v["also"], v["felso"], v["kor"], v["magas"]
    rows = [
        *v["vendegek"],
        (low - 1, 30, True),
        (low, 30, False),
        (high, 30, False),
        (high + 1, 30, False),
        (low, age - 1, False),
        (tall, age, False),
    ]
    return [{"call": f"felulhet{row!r}"} for row in rows]
