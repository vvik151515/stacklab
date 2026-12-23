TITLE = "Ismétli magát a madár?"
CHAPTER = "M1"
OBJECTIVES = "M1.o5"

TASK = """
Egy madarász hangokra bontja a rigó énekét, és azt szeretné tudni, hány hangot érdemes visszanéznie, ha a következőt akarja megjósolni. Ehhez azt kell látnia, hányszor ismétlődik ugyanaz az előzmény.

Írj egy `ismetlodes(hangok, n)` függvényt. Előzménynek azt az `n` egymás utáni hangot nevezzük, amely **után van még hang** az énekben. Az eredmény két szám egy tuple-ben: hány különböző előzmény van, és közülük hány fordul elő legalább kétszer.

A program írja ki az eredményt erre az énekre: `$hangok`, először `n` = 1, majd `n` = 3 értékkel, külön sorban.
"""
SOLUTION = """
def ismetlodes(hangok, n):
    db = {}
    for hely in range(n, len(hangok)):
        elozmeny = tuple(hangok[hely - n : hely])
        db[elozmeny] = db.get(elozmeny, 0) + 1
    ismetelt = [elozmeny for elozmeny in db if db[elozmeny] >= 2]
    return len(db), len(ismetelt)


hangok = $hangok
print(ismetlodes(hangok, 1))
print(ismetlodes(hangok, 3))
"""
WHY = """
Jósolni abból lehet, ami már legalább egyszer előfordult. Egy hangnál kevés különböző előzmény van, és szinte mind ismétlődik; három hangnál sok a különböző, és alig akad köztük ismétlődő. A második szám ezért megmutatja, mennyi adat jut egy-egy környezetre.

Az utolsó `n` hang nem számít, mert nem tudjuk, mi jönne utána. A `range(n, len(hangok))` ezt magától betartja: a `hely` mindig egy valódi folytatásra mutat.

Az előzmény csak tuple-ként lehet kulcs. Ha a hangokat egyszerűen összefűznéd, a `"ti" + "tü"` és egy `"titü"` nevű hang összekeveredne.
"""
MISTAKES = [
    (
        "Az ének végén álló, folytatás nélküli előzményt is beleszámolja.",
        """
def ismetlodes(hangok, n):
    db = {}
    for hely in range(n, len(hangok) + 1):
        elozmeny = tuple(hangok[hely - n : hely])
        db[elozmeny] = db.get(elozmeny, 0) + 1
    return len(db), len([e for e in db if db[e] >= 2])

hangok = $hangok
print(ismetlodes(hangok, 1))
print(ismetlodes(hangok, 3))
""",
    ),
    (
        "Az összes előfordulást számolja a különböző előzmények helyett.",
        """
def ismetlodes(hangok, n):
    db = {}
    for hely in range(n, len(hangok)):
        elozmeny = tuple(hangok[hely - n : hely])
        db[elozmeny] = db.get(elozmeny, 0) + 1
    return sum(db.values()), len([e for e in db if db[e] >= 2])

hangok = $hangok
print(ismetlodes(hangok, 1))
print(ismetlodes(hangok, 3))
""",
    ),
]

HANG = ["ti", "tü", "fi", "csip", "trr"]


def make(rng):
    a, b, c, d = rng.sample(HANG, 4)
    motivum = [a, b, c]
    return {"hangok": [*motivum, d, *motivum, rng.choice([a, b]), d, rng.choice([a, c]), b, d]}


def cases(rng, v):
    groups = [
        (v["hangok"], 1),
        (v["hangok"], 3),
        (["ti", "tü", "ti", "tü", "ti"], 2),
        (["ti", "ti"], 1),
        (["ti", "tü"], 2),
        (["ti", "tü", "fi", "ti", "tü"], 2),
    ]
    return [{"call": f"ismetlodes({', '.join(repr(arg) for arg in args)})"} for args in groups]
