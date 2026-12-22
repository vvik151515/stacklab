TITLE = "Előbb a teszt, aztán a javítás"
CHAPTER = "D2"
OBJECTIVES = "D2.o3"

TASK = """
Egy fordítóiroda programja a szöveg hosszából számol díjat. A `dij(betuk)` függvény a leírás szerint: *minden megkezdett $egyseg betű $ar forint; üres szövegért nem kell fizetni.* Bejelentés érkezett: „A pontosan $pelda betűs szövegért $rossz forintot számoltak $jo helyett.”

1. Írj egy `esetek()` függvényt, amely párok listáját adja: betűszám és a leírás szerinti díj. Legyen köztük a bejelentett eset, a nulla, és legalább egy olyan, amely az eredeti programmal is jó volt.
2. Javítsd ki a `dij` függvényt.

Az ellenőrzés az eseteidet az eredeti, hibás függvényen és más hibás változatokon is kipróbálja.
"""
STARTER = """
def dij(betuk):
    egysegek = betuk // $egyseg + 1
    return egysegek * $ar


def esetek():
    return []


print(all(dij(betuk) == vart for betuk, vart in esetek()))
"""
SOLUTION = """
def dij(betuk):
    egysegek = (betuk + $egyseg - 1) // $egyseg
    return egysegek * $ar


def esetek():
    return [(0, 0), (1, $ar), ($egyseg - 1, $ar), ($egyseg, $ar), ($egyseg + 1, 2 * $ar), ($pelda, $jo)]


print(all(dij(betuk) == vart for betuk, vart in esetek()))
"""
WHY = """
Az eredeti program mindig hozzáad egy egységet: `betuk // $egyseg + 1`. Ez mindenhol jó, **kivéve** ahol a hossz pontosan osztható. Ezért nem vette észre senki addig, amíg egy ügyfél el nem találta.

A bejelentett eset önmagában kevés. Egy olyan „javítás”, amely minden szövegnél eggyel kevesebb egységet számol, azt is jónak mutatná. Az egység alatti és fölötti szomszéd tartja a javítást a helyén.
"""
MISTAKES = [
    (
        "A bejelentett eset benne van, de a hasonló hosszúak nem: a túl keveset számoló javítást is átengedné.",
        """
def dij(betuk):
    egysegek = (betuk + $egyseg - 1) // $egyseg
    return egysegek * $ar


def esetek():
    return [(0, 0), ($egyseg, $ar), ($pelda, $jo)]


print(all(dij(betuk) == vart for betuk, vart in esetek()))
""",
    ),
    (
        "A függvény javítása elmaradt: üres szövegre és pontos többszörösre is eggyel többet számol.",
        """
def dij(betuk):
    egysegek = betuk // $egyseg + 1
    return egysegek * $ar


def esetek():
    return [(0, 0), (1, $ar), ($egyseg - 1, $ar), ($egyseg, $ar), ($egyseg + 1, 2 * $ar), ($pelda, $jo)]


print(all(dij(betuk) == vart for betuk, vart in esetek()))
""",
    ),
    (
        "Kerekít a megkezdett egység helyett, ezért a kevés betűs maradékot nem számolja fel.",
        """
def dij(betuk):
    egysegek = round(betuk / $egyseg)
    return egysegek * $ar


def esetek():
    return [(0, 0), (1, $ar), ($egyseg - 1, $ar), ($egyseg, $ar), ($egyseg + 1, 2 * $ar), ($pelda, $jo)]


print(all(dij(betuk) == vart for betuk, vart in esetek()))
""",
    ),
]


def make(rng):
    unit, price, times = rng.choice([500, 1000, 1500, 1800]), rng.choice([1200, 1500, 1900, 2400]), rng.choice([2, 3, 4])
    return {"egyseg": unit, "ar": price, "pelda": unit * times, "jo": price * times, "rossz": price * (times + 1)}


def cases(rng, v):
    u, p = v["egyseg"], v["ar"]
    values = [{"call": f"dij({n})"} for n in (v["pelda"], 0, 1, u - 1, u, u + 1, 2 * u + u // 10)]
    formulas = [f"(b + {u - 1}) // {u} * {p}", f"(b // {u} + 1) * {p}", f"b // {u} * {p}", f"max(1, (b + {u - 1}) // {u}) * {p}"]
    return values + [{"call": f"all(({p} * 0 + {f}) == vart for b, vart in esetek())"} for f in formulas]
