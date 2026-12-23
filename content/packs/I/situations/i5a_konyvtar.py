TITLE = "Késve visszahozott könyv"
CHAPTER = "I5a"
OBJECTIVES = "I5a.o2"

TASK = """
Egy városi könyvtár angol nyelvű szabályzata a külföldi olvasóknak:

> *Books can be kept for up to $hatarido days. After that, the fee is $dij Ft for each extra day, but it never exceeds $legtobb Ft. Readers under 14 pay nothing, unless the book is more than $turelem days late.*

Írd meg a `kesedelem(nap, kor)` függvényt: a `nap` azt jelenti, hány napig volt kint a könyv, a `kor` az olvasó életkora. Az eredmény a fizetendő összeg.

A program végén írd ki az eredményt $nap napra és $kor éves olvasóra.
"""
SOLUTION = """
def kesedelem(nap, kor):
    keses = nap - $hatarido
    if keses <= 0:
        return 0
    if kor < 14 and not keses > $turelem:
        return 0
    return min(keses * $dij, $legtobb)


print(kesedelem($nap, $kor))
"""
WHY = """
Négy határ van a szövegben, és mindegyikhez más szó tartozik. Az *up to* a határidő napját még megengedi, a *never exceeds* a legnagyobb összeget is, az *under 14* a tizennégyet már nem, a *more than … late* pedig a **késés** napjaira vonatkozik, nem az összes napra.

A gyerekekről szóló mondatban két feltétel van: a kor és a kivétel. Az *unless* az `and not` alakkal fordítható le. Ha a kivétel teljesül, a gyerek ugyanúgy fizet, mint más, vagyis a teljes késésért.
"""
MISTAKES = [
    (
        "A gyerekeknél az összes napot veti össze a türelmi idővel, pedig a késésről van szó.",
        """
def kesedelem(nap, kor):
    keses = nap - $hatarido
    if keses <= 0:
        return 0
    if kor < 14 and not nap > $turelem:
        return 0
    return min(keses * $dij, $legtobb)


print(kesedelem($nap, $kor))
""",
    ),
    (
        "A tizennégy évest is gyereknek veszi.",
        """
def kesedelem(nap, kor):
    keses = nap - $hatarido
    if keses <= 0:
        return 0
    if kor <= 14 and not keses > $turelem:
        return 0
    return min(keses * $dij, $legtobb)


print(kesedelem($nap, $kor))
""",
    ),
    (
        "Nem figyel a legnagyobb összegre.",
        """
def kesedelem(nap, kor):
    keses = nap - $hatarido
    if keses <= 0:
        return 0
    if kor < 14 and not keses > $turelem:
        return 0
    return keses * $dij


print(kesedelem($nap, $kor))
""",
    ),
]


def make(rng):
    deadline, fee, patience = rng.choice([14, 21, 28, 30]), rng.choice([40, 50, 60, 80]), rng.randint(5, 12)
    return {
        "hatarido": deadline,
        "dij": fee,
        "turelem": patience,
        "legtobb": fee * rng.randint(20, 30),
        "nap": deadline + rng.randint(1, patience),
        "kor": rng.randint(20, 70),
    }


def cases(rng, v):
    limit, late = v["hatarido"], v["turelem"]
    pairs = [
        (v["nap"], v["kor"]),
        (limit, 40),
        (limit + 1, 40),
        (limit + 200, 40),
        (limit + late, 13),
        (limit + late + 1, 13),
        (limit + 1, 14),
        (limit + 1, 13),
    ]
    return [{"call": f"kesedelem({days}, {age})"} for days, age in pairs]
