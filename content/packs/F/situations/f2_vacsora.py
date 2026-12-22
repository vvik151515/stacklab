TITLE = "Közös vacsora, pontos elszámolás"
CHAPTER = "F2"
OBJECTIVES = "F2.o5"

TASK = """
Egy baráti társaság együtt vacsorázik, és egyenlően osztja el a számlát. Az étterem gépe euróban adja a tételeket, például `19.99`. A számlát **pontosan** ki kell fizetni: egy cent sem hiányozhat, és több sem lehet.

Írj egy `resz(tetelek, fo)` függvényt, amely `fo` elemű listát ad: ki hány **centet** fizet. A részek legfeljebb egy centtel térhetnek el, és a nagyobbak állnak elöl.

A program végén írd ki az eredményt ezekre a tételekre: `$tetelek`, **$fo** főre.
"""
SOLUTION = """
def resz(tetelek, fo):
    osszeg = sum([round(tetel * 100) for tetel in tetelek])
    alap = osszeg // fo
    maradek = osszeg % fo
    return [alap + 1] * maradek + [alap] * (fo - maradek)


print(resz($tetelek, $fo))
"""
WHY = """
A `19.99` törtként csak közelítés: a százszorosa `1998.9999…`, és az `int` ebből 1998-at csinál. Ezért kell `round`, és ezért kell **tételenként** centre váltani, mielőtt összeadsz.

Onnantól minden szám egész. Az egész osztás megadja a mindenkire jutó részt, a maradék pedig pontosan annyi cent, ahány embernek eggyel többet kell fizetnie.
"""
MISTAKES = [
    (
        "Az int levágja a törtet, ezért egyes tételekből eltűnik egy cent.",
        """
def resz(tetelek, fo):
    osszeg = sum([int(tetel * 100) for tetel in tetelek])
    alap = osszeg // fo
    maradek = osszeg % fo
    return [alap + 1] * maradek + [alap] * (fo - maradek)

print(resz($tetelek, $fo))
""",
    ),
    (
        "Mindenki kerekített részt fizet, és az összeg eltér a számlától.",
        """
def resz(tetelek, fo):
    osszeg = sum([round(tetel * 100) for tetel in tetelek])
    return [round(osszeg / fo)] * fo

print(resz($tetelek, $fo))
""",
    ),
    (
        "A teljes maradékot egy ember fizeti, a többiek kevesebbet.",
        """
def resz(tetelek, fo):
    osszeg = sum([round(tetel * 100) for tetel in tetelek])
    alap = osszeg // fo
    return [alap + osszeg % fo] + [alap] * (fo - 1)

print(resz($tetelek, $fo))
""",
    ),
]


def make(rng):
    items = [19.99, *(rng.randint(500, 2500) / 100 for _ in range(rng.randint(2, 4)))]
    return {"tetelek": items, "fo": rng.choice([3, 4, 6])}


def cases(rng, v):
    calls = [
        f"resz({v['tetelek']}, {v['fo']})",
        "resz([19.99, 1.10, 2.20], 4)",
        "resz([100], 3)",
        "resz([0.29, 0.57, 1.15], 5)",
        "resz([10.02], 4)",
        "resz([], 2)",
        f"resz([{rng.randint(100, 9999) / 100}], 7)",
    ]
    return [{"call": c} for c in calls]
