TITLE = "Szétválogatott hibajegyek"
CHAPTER = "D1"
OBJECTIVES = "D1.o2"
KIND = "debug"

TASK = """
Egy iskolában a diákok beküldik, mit írt ki a gép, amikor nem futott a programjuk. Az oktató szeretné látni, kihez milyen segítség kell:

- `parancs`: a terminál nem ismerte a parancsot;
- `útvonal`: a Python elindult, de a programfájlt nem találta;
- `program`: a program elindult, és **futás közben** vagy a szövege miatt hibázott.

A mostani program egy bejegyzésnél téved. Ha a diák programja maga próbál megnyitni egy hiányzó adatfájlt, abban az üzenetben is szerepel a `No such file or directory`, de előtte ott áll, hogy `Traceback`: a program tehát már futott. Javítsd ki a `kinek` függvényt.
"""
STARTER = """
def kinek(uzenet):
    if "is not recognized" in uzenet:
        return "parancs"
    if "No such file or directory" in uzenet:
        return "útvonal"
    return "program"


for uzenet in $jegyek:
    print(kinek(uzenet))
"""
SOLUTION = """
def kinek(uzenet):
    if "is not recognized" in uzenet:
        return "parancs"
    if "Traceback" in uzenet:
        return "program"
    if "No such file or directory" in uzenet:
        return "útvonal"
    return "program"


for uzenet in $jegyek:
    print(kinek(uzenet))
"""
WHY = """
A kérdés mindig az, **meddig jutott el** a gép. A `Traceback` azt jelenti, hogy a program már futott, tehát a parancs és a program útvonala is jó volt. Ezt kell előbb megnézni, mert ez zárja ki a másik két lehetőséget.

A `No such file or directory` csak annyit mond, hogy valaki valamit nem talált. Hogy ki kereste, a Python a programot vagy a program az adatfájlját, azt az üzenet többi része mutatja meg.

A feltételek sorrendje itt a megoldás része: ugyanaz a három feltétel más sorrendben rossz választ ad.
"""
MISTAKES = [
    (
        "A Traceback feltétel az útvonal vizsgálata után áll, ezért a futás közbeni fájlhibánál sosem jut el odáig.",
        """
def kinek(uzenet):
    if "is not recognized" in uzenet:
        return "parancs"
    if "No such file or directory" in uzenet:
        return "útvonal"
    if "Traceback" in uzenet:
        return "program"
    return "program"

for uzenet in $jegyek:
    print(kinek(uzenet))
""",
    ),
    (
        "Az útvonalhibát teljesen kivette, így a nem talált programfájl is programhibának látszik.",
        """
def kinek(uzenet):
    if "is not recognized" in uzenet:
        return "parancs"
    return "program"

for uzenet in $jegyek:
    print(kinek(uzenet))
""",
    ),
    (
        "Csak a Traceback szót tekinti programhibának; a szintaktikai hibánál nincs Traceback, az mégis a programé.",
        """
def kinek(uzenet):
    if "is not recognized" in uzenet:
        return "parancs"
    if "Traceback" in uzenet:
        return "program"
    return "útvonal"

for uzenet in $jegyek:
    print(kinek(uzenet))
""",
    ),
]

NAMES = ["leltar", "etlap", "jegyek", "futas", "naplo", "kvizjatek"]


def _tickets(rng):
    a, b, c, d = rng.sample(NAMES, 4)
    line = rng.randint(2, 40)
    texts = [
        f"{rng.choice(['pyhton', 'pyton', 'phyton'])} : The term is not recognized as the name of a cmdlet",
        f"python.exe: can't open file '{a}.py': [Errno 2] No such file or directory",
        f"Traceback (most recent call last): File '{b}.py', line {line} "
        f"FileNotFoundError: [Errno 2] No such file or directory: '{b}.csv'",
        f"File '{c}.py', line {line} SyntaxError: '(' was never closed",
        f"Traceback (most recent call last): File '{d}.py', line {line} NameError: name 'ar' is not defined",
    ]
    rng.shuffle(texts)
    return texts


def make(rng):
    return {"jegyek": _tickets(rng)}


def cases(rng, v):
    return [{"call": f"kinek({text!r})"} for text in v["jegyek"]]
