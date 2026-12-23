TITLE = "Aki szól, és aki dönt"
CHAPTER = "P9"
OBJECTIVES = "P9.o3 P9.o4"

TASK = """
Egy nagykereskedés rendelései `áru;darab;egységár` alakú sorokban érkeznek. Két függvényt írj:

1. `tetel(sor)`: visszaadja a tétel árát (darab × egységár). `ValueError` kivételt vált ki, ha a sor nem három mezőből áll, ha a darab vagy az ár nem egész szám, vagy ha a darab kisebb, mint 1. Nulla forintos ár lehet, negatív nem.
2. `rendeles(sorok)`: a sorok listájából egy tuple-t ad vissza: `(végösszeg, hibás sorok sorszámai)`. A számozás 1-től indul, a hibás sor nem számít bele az összegbe. Például: `($osszeg, [2])`.

A `rendeles` a `tetel` függvényt használja. Az ellenőrzés mindkettőt meghívja.
"""
SOLUTION = """
def tetel(sor):
    aru, darab, ar = sor.split(";")
    darab, ar = int(darab), int(ar)
    if darab < 1 or ar < 0:
        raise ValueError(f"legalább 1 darab és nem negatív ár kell: {sor}")
    return darab * ar


def rendeles(sorok):
    osszeg = 0
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        try:
            osszeg += tetel(sor)
        except ValueError:
            hibasak.append(szam)
    return osszeg, hibasak
"""
WHY = """
A `tetel` tudja, mi a hibás sor, de azt nem, hogy mi legyen vele. A `rendeles` tudja, hogy a többi sorral folytatni kell. Ezért az egyik szól, a másik dönt, és a szabályokat csak egy helyen kell leírni.

A mezők számáról és a nem számokról a Python magától szól. A nulla vagy negatív darabról nem: abból hibátlan, csak értelmetlen szorzat lenne.
"""
MISTAKES = [
    (
        "A `tetel` a rossz sorra 0 értéket ad vissza, ezért a hívó nem tud a hibáról: nem kerül be a sorszáma.",
        """
def tetel(sor):
    aru, darab, ar = sor.split(";")
    darab, ar = int(darab), int(ar)
    if darab < 1 or ar < 0:
        return 0
    return darab * ar


def rendeles(sorok):
    osszeg = 0
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        try:
            osszeg += tetel(sor)
        except ValueError:
            hibasak.append(szam)
    return osszeg, hibasak
""",
    ),
    (
        "A nulla vagy negatív darabot elfogadja. Az `int` ezekre nem szól, ezt a szabályt neked kell leírnod.",
        """
def tetel(sor):
    aru, darab, ar = sor.split(";")
    darab, ar = int(darab), int(ar)
    return darab * ar


def rendeles(sorok):
    osszeg = 0
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        try:
            osszeg += tetel(sor)
        except ValueError:
            hibasak.append(szam)
    return osszeg, hibasak
""",
    ),
    (
        "A 0 forintos árat hibásnak veszi, pedig a leírás szerint lehet ilyen.",
        """
def tetel(sor):
    aru, darab, ar = sor.split(";")
    darab, ar = int(darab), int(ar)
    if darab < 1 or ar < 1:
        raise ValueError(f"legalább 1 darab és nem negatív ár kell: {sor}")
    return darab * ar


def rendeles(sorok):
    osszeg = 0
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        try:
            osszeg += tetel(sor)
        except ValueError:
            hibasak.append(szam)
    return osszeg, hibasak
""",
    ),
    (
        "Az első hibás sornál abbahagyja, a többi tétel kimarad az összegből.",
        """
def tetel(sor):
    aru, darab, ar = sor.split(";")
    darab, ar = int(darab), int(ar)
    if darab < 1 or ar < 0:
        raise ValueError(f"legalább 1 darab és nem negatív ár kell: {sor}")
    return darab * ar


def rendeles(sorok):
    osszeg = 0
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        try:
            osszeg += tetel(sor)
        except ValueError:
            hibasak.append(szam)
            break
    return osszeg, hibasak
""",
    ),
]


def make(rng):
    a, b = rng.randint(2, 9), rng.randint(2, 9)
    x, y = rng.randint(3, 20) * 50, rng.randint(3, 20) * 50
    return {"a": a, "b": b, "x": x, "y": y, "osszeg": a * x + b * y}


def cases(rng, v):
    first = [f"alma;{v['a']};{v['x']}", "körte;sok;300", f"szilva;{v['b']};{v['y']}"]
    second = ["dió;0;900", "mák;-2;700", "ajándék;1;0", "só;3;-5", "bors", "liszt;2;400"]
    calls = [
        f"rendeles({first!r})",
        f"rendeles({second!r})",
        "rendeles([])",
        "tetel('cukor;4;350')",
        "tetel('minta;1;0')",
    ]
    bad = ["cukor;0;350", "cukor;-1;350", "cukor;2;-1", "cukor;2", "cukor;2;300;Ft", "cukor;két;300"]
    return [{"call": c} for c in calls] + [{"call": f"tetel({row!r})", "raises": "ValueError"} for row in bad]
