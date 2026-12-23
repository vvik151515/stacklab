TITLE = "Mi van még hátra?"
CHAPTER = "E1a"
OBJECTIVES = "E1a.o4"

TASK = """
Egy akvárium szűrője időnként leáll, és a gondozó hibanaplót vezet. Egy sor három részből áll, `" | "` jelekkel elválasztva: a feltevés, a próba, és az eredmény. Az eredmény `elvetve`, `igazolva` vagy `?` (még nem próbálta ki).

Írj egy `teendok(naplo)` függvényt, amely megadja, mi van még hátra: a ki nem próbált sorokból `(feltevés, próba)` párok listáját, a napló sorrendjében. Ha már van igazolt feltevés, nincs több teendő: az eredmény üres lista.

A program végén írd ki, mi van hátra ebből: `$naplo`
"""
SOLUTION = """
def teendok(naplo):
    nyitott = []
    for sor in naplo:
        feltetel, proba, eredmeny = sor.split(" | ")
        if eredmeny == "igazolva":
            return []
        if eredmeny == "?":
            nyitott.append((feltetel, proba))
    return nyitott


print(teendok($naplo))
"""
WHY = """
Az elvetett sor is a naplóban marad, csak nem teendő. Éppen ezért nem próbálja ki senki másodszor.

Az igazolt feltevés bárhol állhat a naplóban, akár a legvégén. Ezért az addig összegyűjtött teendőket is el kell dobni, amikor felbukkan, nem elég a ciklust abbahagyni.
"""
MISTAKES = [
    (
        "Az igazolt sornál csak abbahagyja a keresést, és az addig gyűjtött teendőket visszaadja.",
        """
def teendok(naplo):
    nyitott = []
    for sor in naplo:
        feltetel, proba, eredmeny = sor.split(" | ")
        if eredmeny == "igazolva":
            return nyitott
        if eredmeny == "?":
            nyitott.append((feltetel, proba))
    return nyitott


print(teendok($naplo))
""",
    ),
    (
        "Az igazolt feltevéssel nem törődik.",
        """
def teendok(naplo):
    nyitott = []
    for sor in naplo:
        feltetel, proba, eredmeny = sor.split(" | ")
        if eredmeny == "?":
            nyitott.append((feltetel, proba))
    return nyitott


print(teendok($naplo))
""",
    ),
    (
        "Az elvetetteket is újra ki akarja próbálni.",
        """
def teendok(naplo):
    nyitott = []
    for sor in naplo:
        feltetel, proba, eredmeny = sor.split(" | ")
        if eredmeny == "igazolva":
            return []
        if eredmeny != "igazolva":
            nyitott.append((feltetel, proba))
    return nyitott


print(teendok($naplo))
""",
    ),
]

GUESSES = [
    ("Eldugult a szivacs", "kivenni a szivacsot"),
    ("Kilazult a dugó", "másik aljzat"),
    ("Kevés a víz", "feltölteni a jelig"),
    ("Levegős a szivattyú", "megdönteni a házat"),
    ("Rossz az időzítő", "kiiktatni az időzítőt"),
]


def make(rng):
    rows = rng.sample(GUESSES, 4)
    marks = ["?", "elvetve", "?", "elvetve"]
    rng.shuffle(marks)
    return {"naplo": [f"{guess} | {test} | {mark}" for (guess, test), mark in zip(rows, marks, strict=True)]}


def cases(rng, v):
    logs = [
        v["naplo"],
        [],
        ["A | b | elvetve"],
        ["A | b | ?", "C | d | igazolva"],
        ["A | b | igazolva", "C | d | ?"],
        ["Z | b | ?", "A | d | ?"],
        ["Miért? | b | elvetve", "A | mi az? | ?"],
    ]
    return [{"call": f"teendok({log!r})"} for log in logs]
