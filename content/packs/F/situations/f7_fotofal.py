TITLE = "Keret az esküvői képekre"
CHAPTER = "F7"
OBJECTIVES = "F7.o1"
KIND = "debug"

TASK = """
Egy esküvői fotófal programja kész keretező függvényt használ. A leírásának fejléce:

> keret(kep, /, felirat="", *, szin="fehér", vastag=1)

A `cimke(kep, nev)` függvénynek olyan keretet kellene kérnie, amelyen a `nev` a felirat, a szín `$szin`, a vastagság pedig $vastag. A hívás hibával leáll. Olvasd össze az üzenetet a fejléccel, és javítsd ki a hívást. A `keret` függvényhez ne nyúlj: azt más írta, és más programok is használják.
"""
STARTER = """
def keret(kep, /, felirat="", *, szin="fehér", vastag=1):
    return f"{kep} | {felirat or '-'} | {szin} | {vastag}"


def cimke(kep, nev):
    return keret(kep=kep, nev, "$szin", $vastag)


print(cimke("$kep", "$nev"))
"""
SOLUTION = """
def keret(kep, /, felirat="", *, szin="fehér", vastag=1):
    return f"{kep} | {felirat or '-'} | {szin} | {vastag}"


def cimke(kep, nev):
    return keret(kep, nev, szin="$szin", vastag=$vastag)


print(cimke("$kep", "$nev"))
"""
WHY = """
A `/` előtti `kep` csak hely szerint adható át, a `*` utáni `szin` és `vastag` csak névvel. A `felirat` a kettő között áll, ezért mindkét módon jó.

A kapott sorban ráadásul név szerinti érték után hely szerinti következett. Ezt a Python már a program beolvasásakor visszautasítja, még azelőtt, hogy a fejlécet megnézné. Az első üzenet javítása után ezért jöhetett egy második, más hiba.
"""
MISTAKES = [
    (
        "A vastagság kimaradt, ezért az alapérték maradt érvényben.",
        """
def keret(kep, /, felirat="", *, szin="fehér", vastag=1):
    return f"{kep} | {felirat or '-'} | {szin} | {vastag}"

def cimke(kep, nev):
    return keret(kep, nev, szin="$szin")

print(cimke("$kep", "$nev"))
""",
    ),
    (
        "A név a szín helyére került, a felirat pedig üres maradt.",
        """
def keret(kep, /, felirat="", *, szin="fehér", vastag=1):
    return f"{kep} | {felirat or '-'} | {szin} | {vastag}"

def cimke(kep, nev):
    return keret(kep, szin=nev, vastag=$vastag)

print(cimke("$kep", "$nev"))
""",
    ),
]

SZINEK = ["arany", "ezüst", "bordó", "krém", "zöld"]
NEVEK = ["Lili és Ábel", "Nóra és Zoé", "Kende és Emma", "Ivó és Hanna"]


def make(rng):
    return {
        "kep": f"kep{rng.randint(10, 99)}.jpg",
        "nev": rng.choice(NEVEK),
        "szin": rng.choice(SZINEK),
        "vastag": rng.randint(2, 6),
    }


def cases(rng, v):
    pairs = [(v["kep"], v["nev"]), ("a.jpg", ""), ("tanc.png", "A násznép"), ("torta.jpg", rng.choice(NEVEK))]
    return [{"call": f"cimke({kep!r}, {nev!r})"} for kep, nev in pairs]
