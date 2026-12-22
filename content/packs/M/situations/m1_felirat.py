TITLE = "Hányszor hangzik el?"
CHAPTER = "M1"
OBJECTIVES = "M1.o1"

TASK = """
Egy filmklub a feliratokból gyűjti ki, hányszor hangzik el egy szó. A `$szo` szót a program most túl kevésszer találja meg, mert a feliratban nagybetűvel, vesszővel vagy kérdőjellel együtt is előfordul.

Írj egy `hanyszor(sorok, szo)` függvényt, amely megszámolja a szó előfordulásait a felirat soraiban. Az egész szó számít: a `napos` nem `nap`. A kis- és nagybetű mindkét oldalon közömbös. A szóhoz tapadhat pont, vessző, kérdőjel, felkiáltójel, kettőspont és a három pont is (`...`), a szó elején pedig gondolatjel, amely mindig egy sima `-`. A szó közepén nincs írásjel.

A program végén írd ki az eredményt erre: `$sorok`, a keresett szó: `$szo`.
"""
SOLUTION = """
def darabol(sor):
    sor = sor.lower()
    for jel in ".,?!:-":
        sor = sor.replace(jel, " ")
    return sor.split()


def hanyszor(sorok, szo):
    return sum([darabol(sor).count(szo.lower()) for sor in sorok])


print(hanyszor($sorok, "$szo"))
"""
WHY = """
A számlálás csak annyira jó, amennyire a bontás egységes. Ha a `nap`, a `Nap`, a `nap?` és a `-Nap...` négy külön darab marad, a `count` négyből egyet talál meg. A tisztítás ezért a **számlálás előtt** jön, és a keresett szóra is vonatkozik.

Itt az írásjelet el lehetett dobni, mert csak egy szó darabszáma érdekelt minket. Egy szövegíró modellnél megtartanánk a pontot, mert ott a mondat vége is számít.

A `sor.count("nap")` a szöveg belsejében keres, ezért a `napos` és a `holnap` szót is beleszámolná.
"""
MISTAKES = [
    (
        "Csak a szóközöknél vág, ezért az írásjelhez tapadt szavakat nem találja meg.",
        """
def hanyszor(sorok, szo):
    return sum([sor.lower().split().count(szo.lower()) for sor in sorok])

print(hanyszor($sorok, "$szo"))
""",
    ),
    (
        "A szöveg belsejében keres, ezért hosszabb szavak részletét is beleszámolja.",
        """
def hanyszor(sorok, szo):
    return sum([sor.lower().count(szo.lower()) for sor in sorok])

print(hanyszor($sorok, "$szo"))
""",
    ),
    (
        "A felirat kisbetűs lett, a keresett szó viszont nem.",
        """
def darabol(sor):
    sor = sor.lower()
    for jel in ".,?!:-":
        sor = sor.replace(jel, " ")
    return sor.split()

def hanyszor(sorok, szo):
    return sum([darabol(sor).count(szo) for sor in sorok])

print(hanyszor($sorok, "$szo"))
""",
    ),
]

WORDS = ["nap", "ház", "part", "kert"]


def _lines(rng, word):
    options = [
        f"-{word.capitalize()}...",
        f"Ez a {word}?",
        f"Szép {word}, igaz?",
        f"A {word}os oldal az.",
        f"Mondd: {word}!",
        f"{word.capitalize()} {word} után.",
        "Induljunk.",
    ]
    return rng.sample(options, 5)


def make(rng):
    word = rng.choice(WORDS)
    return {"szo": word, "sorok": [*_lines(rng, word), f"-{word.capitalize()}? Az a {word}os?"]}


def cases(rng, v):
    word = v["szo"]
    calls = [
        (v["sorok"], word),
        ([f"-{word.capitalize()}...", f"{word}: {word}, {word}!"], word),
        ([f"A {word}os oldal.", f"Hol{word}"], word),
        ([f"Ez a {word.upper()}."], word.capitalize()),
        ([], word),
        (["", "-", "..."], word),
    ]
    return [{"call": f"hanyszor({a!r}, {b!r})"} for a, b in calls]
