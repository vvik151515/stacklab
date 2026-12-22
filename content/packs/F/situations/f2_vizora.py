TITLE = "Az átfordult vízóra"
CHAPTER = "F2"
OBJECTIVES = "F2.o2"

TASK = """
Egy társasház gondnoka minden hónap végén leolvassa a vízórát. A régi óra **$jegyek számjegyű**, és csak egész köbmétert mutat; ha betelt, nulláról folytatja. A táblázat szerint az egyik hónapban a ház hatalmas negatív mennyiséget fogyasztott.

Írj egy `fogyasztas(allasok, jegyek)` függvényt: a leolvasásokból (egész számok, időrendben) a havi fogyasztások listáját adja. Egy hónap alatt az óra legfeljebb egyszer fordul át. Egyetlen leolvasásból még nincs fogyasztás, az eredmény üres lista.

A program végén írd ki az eredményt ezekre: `$allasok`
"""
SOLUTION = """
def fogyasztas(allasok, jegyek):
    kor = 10**jegyek
    return [(uj - regi) % kor for regi, uj in zip(allasok, allasok[1:])]


print(fogyasztas($allasok, $jegyek))
"""
WHY = """
Ez ugyanaz a túlcsordulás, mint a bájtnál vagy a 32 bites számlálónál, csak tízes számrendszerben: a rendelkezésre álló jegyek száma szabja meg, hány érték van. A kör hossza **10 a jegyek számára emelve**, nem a legnagyobb kijelezhető szám.

A maradékos osztás a rendes hónapokat nem változtatja meg, ezért nem kell külön ág az átfordulásra.
"""
MISTAKES = [
    (
        "Az átfordulás negatív számként marad az eredményben.",
        """
def fogyasztas(allasok, jegyek):
    return [uj - regi for regi, uj in zip(allasok, allasok[1:])]

print(fogyasztas($allasok, $jegyek))
""",
    ),
    (
        "A kör hossza eggyel rövidebb: a 0 állás is egy érték.",
        """
def fogyasztas(allasok, jegyek):
    kor = 10**jegyek - 1
    return [(uj - regi) % kor for regi, uj in zip(allasok, allasok[1:])]

print(fogyasztas($allasok, $jegyek))
""",
    ),
    (
        "Az előjelet eldobja, és így egy hihető, de hamis mennyiség marad.",
        """
def fogyasztas(allasok, jegyek):
    return [abs(uj - regi) for regi, uj in zip(allasok, allasok[1:])]

print(fogyasztas($allasok, $jegyek))
""",
    ),
]


def _readings(rng, digits, months):
    value = 10**digits - rng.randint(40, 90)
    out = [value]
    for _ in range(months):
        value = (value + rng.randint(25, 60)) % 10**digits
        out.append(value)
    return out


def make(rng):
    digits = rng.choice([4, 5])
    return {"jegyek": digits, "allasok": _readings(rng, digits, 4)}


def cases(rng, v):
    calls = [
        f"fogyasztas({v['allasok']}, {v['jegyek']})",
        f"fogyasztas({_readings(rng, 6, 3)}, 6)",
        "fogyasztas([100, 130, 130, 175], 4)",
        "fogyasztas([9999, 0], 4)",
        "fogyasztas([512], 4)",
        "fogyasztas([], 4)",
    ]
    return [{"call": c} for c in calls]
