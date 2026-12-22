TITLE = "A garázskapu programja"
CHAPTER = "F1"
OBJECTIVES = "F1.o1"

TASK = """
Egy garázskapu vezérlője egyszerű parancsokat hajt végre. A program parancsok listája, minden parancs egy művelet és egy szám:

- `("EMEL", n)`: a kapu `n` centimétert emelkedik;
- `("SULLYED", n)`: a kapu `n` centimétert süllyed;
- `("HA_ALATTA", n)`: ha a kapu magassága **kisebb**, mint `n`, a program az **elejéről** (a 0. parancstól) folytatódik; különben a következővel;
- `("VEGE", 0)`: a program megáll.

Írj egy `futtat(program)` függvényt, amely 0 cm-ről indul, végrehajtja a programot, és egy tuple-t ad vissza: a kapu magasságát és a végrehajtott parancsok számát. A `HA_ALATTA` és a `VEGE` is egy-egy végrehajtott parancs.

A program végén írd ki az eredményt erre: `$program`
"""
SOLUTION = """
def futtat(program):
    magassag = 0
    szamlalo = 0
    lepes = 0
    while True:
        muvelet, n = program[szamlalo]
        szamlalo += 1
        lepes += 1
        if muvelet == "EMEL":
            magassag += n
        elif muvelet == "SULLYED":
            magassag -= n
        elif muvelet == "HA_ALATTA" and magassag < n:
            szamlalo = 0
        elif muvelet == "VEGE":
            return magassag, lepes


print(futtat($program))
"""
WHY = """
A vezérlő ugyanúgy működik, mint a fejezet mini processzora: egy számláló mutatja a következő parancsot, és az ugrás ezt írja át. A `for` ciklus itt nem elég, mert a parancsok sorrendje futás közben dől el.

A számlálót a parancs elővétele után rögtön növeld. Így az ugrás egyszerűen felülírja, és nem marad ki a 0. parancs.
"""
MISTAKES = [
    (
        "Az ugrás után a számláló még lép egyet, ezért a 0. parancs kimarad.",
        """
def futtat(program):
    magassag = 0
    szamlalo = 0
    lepes = 0
    while lepes < 1000:
        muvelet, n = program[szamlalo]
        lepes += 1
        if muvelet == "EMEL":
            magassag += n
        elif muvelet == "SULLYED":
            magassag -= n
        elif muvelet == "HA_ALATTA" and magassag < n:
            szamlalo = 0
        elif muvelet == "VEGE":
            return magassag, lepes
        szamlalo += 1
    return magassag, lepes

print(futtat($program))
""",
    ),
    (
        "Az elérendő magasságnál is újraindul, pedig csak alatta kellene.",
        """
def futtat(program):
    magassag = 0
    szamlalo = 0
    lepes = 0
    while True:
        muvelet, n = program[szamlalo]
        szamlalo += 1
        lepes += 1
        if muvelet == "EMEL":
            magassag += n
        elif muvelet == "SULLYED":
            magassag -= n
        elif muvelet == "HA_ALATTA" and magassag <= n:
            szamlalo = 0
        elif muvelet == "VEGE":
            return magassag, lepes

print(futtat($program))
""",
    ),
    (
        "A parancsokat egyszer, sorban hajtja végre, ugrás nélkül.",
        """
def futtat(program):
    magassag = 0
    lepes = 0
    for muvelet, n in program:
        lepes += 1
        if muvelet == "EMEL":
            magassag += n
        elif muvelet == "SULLYED":
            magassag -= n
    return magassag, lepes

print(futtat($program))
""",
    ),
]


def _program(up, down, goal):
    return [("EMEL", up), ("SULLYED", down), ("HA_ALATTA", goal), ("VEGE", 0)]


def make(rng):
    up = rng.choice([30, 40, 50])
    return {"program": _program(up, 10, (up - 10) * rng.randint(3, 5))}


def cases(rng, v):
    programs = [
        v["program"],
        _program(20, 5, 15 * rng.randint(2, 6)),
        [("EMEL", 100), ("VEGE", 0)],
        [("VEGE", 0)],
        [("EMEL", 25), ("HA_ALATTA", 60), ("SULLYED", 5), ("VEGE", 0)],
    ]
    return [{"call": f"futtat({p})"} for p in programs]
