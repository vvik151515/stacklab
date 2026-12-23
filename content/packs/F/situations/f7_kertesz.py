TITLE = "Mennyit a kannába?"
CHAPTER = "F7"
OBJECTIVES = "F7.o4"

TASK = """
Egy közösségi kertben többen, több helyről olvasták ki, mennyi tápoldat kell egy kanna vízbe. A kertnek egyetlen szabály kell, és az is, mennyire lehet rá építeni.

Írj egy `adag(leirasok)` függvényt. Minden leírás egy tuple: ki írta, melyik évben, hány milliliter, és hogy visszavonták-e (`True` vagy `False`). A függvény egy szöveget ad vissza:

1. Visszavont leírás semmihez sem használható.
2. Ha maradt leírás a `"gyártó"` nevűtől, a legkésőbbi éve számít: `"12 ml"`.
3. Ha nem maradt, de a többi leírás **mind** ugyanazt az értéket adja, és legalább ketten vannak: `"12 ml, próbáld ki egy növényen"`.
4. Minden más esetben: `"kérdezd meg a gyártót"`.

A program végén írd ki az eredményt erre: `$leirasok`
"""
SOLUTION = """
def adag(leirasok):
    ervenyes = [leiras for leiras in leirasok if not leiras[3]]
    gyari = [(ev, ml) for ki, ev, ml, vissza in ervenyes if ki == "gyártó"]
    if gyari:
        ev, ml = max(gyari)
        return f"{ml} ml"
    ertekek = {ml for ki, ev, ml, vissza in ervenyes}
    if len(ervenyes) >= 2 and len(ertekek) == 1:
        return f"{min(ertekek)} ml, próbáld ki egy növényen"
    return "kérdezd meg a gyártót"


print(adag($leirasok))
"""
WHY = """
A szabályok sorrendje a forrásokról szóló döntés. Előbb kiesik, ami már nem érvényes, akárki írta: egy visszavont gyári leírás rosszabb, mint semmi. Utána az elsődleges forrás dönt, a másodlagosak száma nem számít. Húsz egyforma fórumválasz mögött állhat egyetlen elírás, amelyet mindenki átvett.

Ha csak másodlagos forrás van, az egyezésük jó jel, de nem bizonyíték. Ezért más az eredmény szövege is: a kísérletet egy növényen kell elvégezni, nem az egész kerten.

Két különböző érték közül nem az átlag a jó válasz. Ilyenkor nem tudjuk, és ezt kell kimondani.
"""
MISTAKES = [
    (
        "A visszavont leírásokat is figyelembe veszi.",
        """
def adag(leirasok):
    gyari = [(ev, ml) for ki, ev, ml, vissza in leirasok if ki == "gyártó"]
    if gyari:
        return f"{max(gyari)[1]} ml"
    ertekek = {ml for ki, ev, ml, vissza in leirasok}
    if len(leirasok) >= 2 and len(ertekek) == 1:
        return f"{min(ertekek)} ml, próbáld ki egy növényen"
    return "kérdezd meg a gyártót"

print(adag($leirasok))
""",
    ),
    (
        "A gyári leírások közül az elsőt veszi, nem a legkésőbbit.",
        """
def adag(leirasok):
    ervenyes = [leiras for leiras in leirasok if not leiras[3]]
    for ki, ev, ml, vissza in ervenyes:
        if ki == "gyártó":
            return f"{ml} ml"
    ertekek = {ml for ki, ev, ml, vissza in ervenyes}
    if len(ervenyes) >= 2 and len(ertekek) == 1:
        return f"{min(ertekek)} ml, próbáld ki egy növényen"
    return "kérdezd meg a gyártót"

print(adag($leirasok))
""",
    ),
    (
        "Egyetlen másodlagos forrással is megelégszik.",
        """
def adag(leirasok):
    ervenyes = [leiras for leiras in leirasok if not leiras[3]]
    gyari = [(ev, ml) for ki, ev, ml, vissza in ervenyes if ki == "gyártó"]
    if gyari:
        return f"{max(gyari)[1]} ml"
    ertekek = {ml for ki, ev, ml, vissza in ervenyes}
    if len(ertekek) == 1:
        return f"{min(ertekek)} ml, próbáld ki egy növényen"
    return "kérdezd meg a gyártót"

print(adag($leirasok))
""",
    ),
]

TOBBIEK = ["fórum", "szomszéd", "blog", "videó"]


def make(rng):
    ml = rng.sample(range(5, 40), 4)
    a, b = rng.sample(TOBBIEK, 2)
    return {
        "leirasok": [
            ("gyártó", rng.randint(2015, 2019), ml[0], False),
            (a, 2027, ml[1], False),
            ("gyártó", rng.randint(2020, 2023), ml[2], False),
            ("gyártó", 2025, ml[3], True),
            (b, 2026, ml[1], False),
        ]
    }


def cases(rng, v):
    x, y = rng.sample(range(5, 40), 2)
    groups = [
        v["leirasok"],
        [],
        [("gyártó", 2020, x, True)],
        [("gyártó", 2020, x, True), ("blog", 2024, y, False), ("fórum", 2021, y, False)],
        [("blog", 2024, x, False), ("fórum", 2021, y, False)],
        [("blog", 2024, x, False)],
        [("blog", 2024, x, False), ("fórum", 2021, x, True)],
        [("blog", 2027, y, False), ("videó", 2027, y, False), ("gyártó", 2018, x, False)],
    ]
    return [{"call": f"adag({group!r})"} for group in groups]
