TITLE = "Parkolási díj, szabályokkal"
CHAPTER = "P9"
OBJECTIVES = "P9.o4"

TASK = """
Egy parkolóház automatája a percekből számol díjat. Írd meg a `dij(perc)` függvényt:

- az első $ingyen perc ingyenes, tehát $ingyen percnél még 0 a díj;
- utána **minden megkezdett óra** $ora Ft, a teljes időre számolva: $pelda perc után ez $harom Ft;
- egy jegy legfeljebb egy napig, 1440 percig érvényes. Ha az idő ennél több, vagy negatív, a függvény `ValueError` kivételt váltson ki, és az üzenetben legyen benne a kapott érték.

Az ellenőrzés a függvényt hívja meg, jó és rossz adattal is.
"""
SOLUTION = """
def dij(perc):
    if not 0 <= perc <= 1440:
        raise ValueError(f"0 és 1440 közötti perc kell, ez jött: {perc}")
    if perc <= $ingyen:
        return 0
    return (perc + 59) // 60 * $ora
"""
WHY = """
A függvény elején a szabály, utána a számolás. A negatív időre a számolás is adna valamit, például nulla forintot, és ez jónak látszana. Az automata viszont ebből tudná meg, hogy rossz az órája.

A `print` nem lenne elég: az automatát vezérlő program a visszaadott értéket látja, nem a képernyőt. A megkezdett órát a `(perc + 59) // 60` adja: 60 percnél 1, 61-nél már 2.
"""
MISTAKES = [
    (
        "Rossz adatnál `None` értéket ad vissza. A hívó ezt könnyen elfelejti megnézni, és a hibával számol tovább; itt kivétel kell.",
        """
def dij(perc):
    if not 0 <= perc <= 1440:
        print("Hibás idő:", perc)
        return None
    if perc <= $ingyen:
        return 0
    return (perc + 59) // 60 * $ora
""",
    ),
    (
        "Az 1440 percre is szól, pedig az egy teljes nap, és a leírás szerint még érvényes.",
        """
def dij(perc):
    if not 0 <= perc < 1440:
        raise ValueError(f"0 és 1440 közötti perc kell, ez jött: {perc}")
    if perc <= $ingyen:
        return 0
    return (perc + 59) // 60 * $ora
""",
    ),
    (
        "A negatív időt nem veszi észre, nulla forintot számol rá.",
        """
def dij(perc):
    if perc > 1440:
        raise ValueError(f"0 és 1440 közötti perc kell, ez jött: {perc}")
    if perc <= $ingyen:
        return 0
    return (perc + 59) // 60 * $ora
""",
    ),
    (
        "Kerek óránál egy órával többet számol. 60 perc az első óra vége, nem a második kezdete.",
        """
def dij(perc):
    if not 0 <= perc <= 1440:
        raise ValueError(f"0 és 1440 közötti perc kell, ez jött: {perc}")
    if perc <= $ingyen:
        return 0
    return (perc // 60 + 1) * $ora
""",
    ),
]


def make(rng):
    ora = rng.randint(3, 9) * 100
    return {"ingyen": rng.choice([10, 15, 20]), "ora": ora, "harom": 3 * ora, "pelda": rng.randint(125, 175)}


def cases(rng, v):
    good = [v["pelda"], v["ingyen"], v["ingyen"] + 1, 60, 61, 1440, 0, rng.randint(200, 1300)]
    bad = [1441, -1, -rng.randint(60, 300)]
    return [{"call": f"dij({n})"} for n in good] + [{"call": f"dij({n})", "raises": "ValueError"} for n in bad]
