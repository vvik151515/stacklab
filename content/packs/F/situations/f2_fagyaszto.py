TITLE = "Olvad a fagylalt?"
CHAPTER = "F2"
OBJECTIVES = "F2.o3"

TASK = """
Egy fagylaltozó hűtőpultja percenként küldi a hőmérsékletet. Minden adat egy 16 bites szám: a hőmérséklet **tizedfokban**, előjelesen, kettes komplemensben. A pult kijelzője viszont előjel nélkül mutatja, ezért a −18,0 fokból 65356 lett.

Írj egy `riasztas(nyers, hatar)` függvényt. A `nyers` a beérkezett számok listája, a `hatar` Celsius-fok. Az eredmény a határnál **melegebb** mérések listája, Celsius-fokban, a beérkezés sorrendjében.

A program végén írd ki az eredményt ezekre: `$nyers`, **$hatar** fokos határral.
"""
SOLUTION = """
def riasztas(nyers, hatar):
    fokok = []
    for szam in nyers:
        if szam >= 2**15:
            szam -= 2**16
        fokok.append(szam / 10)
    return [fok for fok in fokok if fok > hatar]


print(riasztas($nyers, $hatar))
"""
WHY = """
A bitek jók, csak rossz olvasattal kerültek a kijelzőre. 16 biten az a szám negatív, amelynek a felső bitje 1, vagyis legalább 32768; ebből 65536-ot kell levonni.

Az átalakítás az osztás **előtt** áll, mert az előjel az egész 16 bites számra vonatkozik. A pozitív számokat, például a kiolvasztás alatti 2,5 fokot, nem szabad bántani.
"""
MISTAKES = [
    (
        "Előjel nélkül olvas, ezért minden fagyott érték forrónak látszik.",
        """
def riasztas(nyers, hatar):
    return [szam / 10 for szam in nyers if szam / 10 > hatar]

print(riasztas($nyers, $hatar))
""",
    ),
    (
        "Mindenből levon 65536-ot, a valóban meleg értékekből is.",
        """
def riasztas(nyers, hatar):
    fokok = [(szam - 65536) / 10 for szam in nyers]
    return [fok for fok in fokok if fok > hatar]

print(riasztas($nyers, $hatar))
""",
    ),
    (
        "Kimarad a tizedfok: a −17,5 fokból −175 lesz.",
        """
def riasztas(nyers, hatar):
    fokok = [szam - 65536 if szam >= 32768 else szam for szam in nyers]
    return [fok for fok in fokok if fok > hatar]

print(riasztas($nyers, $hatar))
""",
    ),
]


def _raw(tenths):
    return [t % 65536 for t in tenths]


def make(rng):
    tenths = [rng.randint(-220, -185), rng.randint(-150, -90), rng.randint(5, 60), rng.randint(-220, -185)]
    return {"nyers": _raw(tenths), "hatar": -18}


def cases(rng, v):
    calls = [
        f"riasztas({v['nyers']}, {v['hatar']})",
        f"riasztas({_raw([-180, -179, -181])}, -18)",
        f"riasztas({_raw([0, 25, -5])}, 0)",
        f"riasztas({_raw([rng.randint(-300, 100) for _ in range(5)])}, -10)",
        "riasztas([], -18)",
        "riasztas([32767, 32768], -4000)",
    ]
    return [{"call": c} for c in calls]
