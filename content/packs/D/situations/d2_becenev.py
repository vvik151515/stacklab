TITLE = "Próbák egy becenévhez"
CHAPTER = "D2"
OBJECTIVES = "D2.o2"

TASK = """
Egy társkereső játékban becenevet kell választani. A leírás: *legalább $also, legfeljebb $felso karakter, és az első karaktere nem lehet számjegy.* A `$minta` például megfelel.

A szabályt ellenőrző függvényt egy másik fejlesztő írja. A te dolgod a próbák összeállítása: írj egy `esetek()` függvényt, amely párok listáját adja: egy becenév, és hogy megfelel-e (`True` vagy `False`).

Az ellenőrzés egy jó és több hibás függvényen próbálja ki az eseteidet. A jónál mindnek egyeznie kell, a hibásak mindegyikénél legalább egynek el kell térnie.

A program végén írd ki, hány eseted van.
"""
SOLUTION = """
def esetek():
    return [
        ("", False),
        ("a" * ($also - 1), False),
        ("a" * $also, True),
        ("a" * $felso, True),
        ("a" * ($felso + 1), False),
        ("$szam" + "a" * $also, False),
        ("a" * $also + "$szam", True),
    ]


print(len(esetek()))
"""
WHY = """
A mondatban három szabály van: alsó határ, felső határ, első karakter. A két határhoz négy próba tartozik.

A számjegynél két dolgot kell külön próbálni: elöl tilos, máshol szabad. Aki csak az elsőt veszi fel, átengedi azt a programot, amely **minden** számjegyet elutasít.

A hosszú neveket szorzással érdemes előállítani: a `"a" * 12` biztosan tizenkét karakter, a kézzel begépelt nem.
"""
MISTAKES = [
    (
        "A számjegyet csak elöl próbálja, ezért átengedi azt, aki bárhol tiltja.",
        """
def esetek():
    return [
        ("", False),
        ("a" * ($also - 1), False),
        ("a" * $also, True),
        ("a" * $felso, True),
        ("a" * ($felso + 1), False),
        ("$szam" + "a" * $also, False),
    ]


print(len(esetek()))
""",
    ),
    (
        "A határoknak csak a belső oldalát nézi.",
        """
def esetek():
    return [
        ("", False),
        ("a" * $also, True),
        ("a" * $felso, True),
        ("$szam" + "a" * $also, False),
        ("a" * $also + "$szam", True),
    ]


print(len(esetek()))
""",
    ),
    (
        "A „legfeljebb” szót úgy érti, hogy a határ már nem fér bele, ezért a jó programot hibásnak mondja.",
        """
def esetek():
    return [
        ("", False),
        ("a" * ($also - 1), False),
        ("a" * $also, True),
        ("a" * $felso, False),
        ("a" * ($felso + 1), False),
        ("$szam" + "a" * $also, False),
        ("a" * $also + "$szam", True),
    ]


print(len(esetek()))
""",
    ),
]

NAMES = ["Csillagos", "Holdfény7", "Napsugaras", "Paprikás", "Sárkányos", "Tengerész", "Varázsló"]


def make(rng):
    return {
        "also": rng.randint(3, 8),
        "felso": rng.randint(10, 24),
        "szam": str(rng.randint(0, 9)),
        "minta": rng.choice(NAMES),
    }


def cases(rng, v):
    a, b = v["also"], v["felso"]
    first = "not n[:1].isdecimal()"
    formulas = [
        f"{a} <= len(n) <= {b} and {first}",
        f"{a} < len(n) <= {b} and {first}",
        f"{a} <= len(n) < {b} and {first}",
        f"{a - 1} <= len(n) <= {b} and {first}",
        f"{a} <= len(n) <= {b + 1} and {first}",
        f"{a} <= len(n) <= {b}",
        f"{a} <= len(n) <= {b} and not any(c.isdecimal() for c in n)",
        f"{a} <= len(n) and {first}",
    ]
    return [{"call": f"all((lambda n: {f})(nev) == jo for nev, jo in esetek())"} for f in formulas]
