TITLE = "Kabátok a ruhatárban"
CHAPTER = "P7"
OBJECTIVES = "P7.o1"

TASK = """
Egy színház ruhatára szótárban tartja, melyik számú bilétához melyik kabát tartozik, például `$ruhatar`.

Írj egy `kiad(ruhatar, bileta)` függvényt, amely visszaadja a bilétához tartozó kabátot, és **kiveszi** a szótárból, hiszen a kabát már nincs a fogason. Ha ilyen biléta nincs, a függvény a `"nincs ilyen biléta"` szöveget adja vissza, és a ruhatár nem változik.

A program végén add ki a $bileta. bilétához tartozó kabátot a példa ruhatárából, és írd ki, mit adott vissza a függvény.
"""
SOLUTION = """
def kiad(ruhatar, bileta):
    if bileta not in ruhatar:
        return "nincs ilyen biléta"
    return ruhatar.pop(bileta)


print(kiad($ruhatar, $bileta))
"""
WHY = """
A `ruhatar[bileta]` hiányzó kulcsnál `KeyError` hibával megállna, ezért előbb az `in` kérdezi meg, van-e ilyen biléta. Ez a kulcsok között keres, nem a kabátok között.

A `pop` egy lépésben adja vissza az értéket és törli a kulcsot. Két lépésben is jó: előbb elteszed az értéket egy változóba, aztán `del ruhatar[bileta]`. Fordított sorrendben már nem lenne mit visszaadni.
"""
MISTAKES = [
    (
        "A függvény a jó kabátot adja vissza, de a szótárban is benne hagyja: ugyanazt a kabátot még egyszer ki lehetne kérni.",
        """
def kiad(ruhatar, bileta):
    return ruhatar.get(bileta, "nincs ilyen biléta")

print(kiad($ruhatar, $bileta))
""",
    ),
    (
        "Hiányzó bilétánál a függvény `None` értéket ad a kért szöveg helyett.",
        """
def kiad(ruhatar, bileta):
    if bileta in ruhatar:
        return ruhatar.pop(bileta)

print(kiad($ruhatar, $bileta))
""",
    ),
    (
        "A program a teljes ruhatárat kiüríti, pedig csak egy kabátot adtunk ki.",
        """
def kiad(ruhatar, bileta):
    if bileta not in ruhatar:
        return "nincs ilyen biléta"
    kabat = ruhatar[bileta]
    for szam in list(ruhatar):
        del ruhatar[szam]
    return kabat

print(kiad($ruhatar, $bileta))
""",
    ),
]

COATS = ["szürke szövetkabát", "piros esőkabát", "fekete bőrdzseki", "kék pufikabát", "barna ballonkabát"]


def make(rng):
    numbers = sorted(rng.sample(range(1, 80), 3))
    coats = rng.sample(COATS, 3)
    return {"ruhatar": dict(zip(numbers, coats, strict=True)), "bileta": rng.choice(numbers)}


def cases(rng, v):
    full, one = v["ruhatar"], v["bileta"]
    missing = 90 + rng.randint(0, 9)
    pairs = [(full, one), (full, missing), ({}, 1), ({5: COATS[0]}, 5), ({5: COATS[0], 6: COATS[0]}, 6)]
    return [{"call": f"(lambda r: (kiad(r, {b}), r))({r})"} for r, b in pairs]
