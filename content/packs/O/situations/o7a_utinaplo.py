TITLE = "Útinapló külön csomagokban"
CHAPTER = "O7a"
OBJECTIVES = "O7a.o2"

TASK = """
Egy utazó egész héten írta a blogját, és egyszer sem mentett. Most szeretné témánként külön rögzíteni. A változások párok listájaként állnak rendelkezésre: fájlnév és téma.

Írj egy `csomagol(valtozasok)` függvényt, amely megadja a leendő commitokat, párok listájaként: a téma és a hozzá tartozó fájlok névsorban.

- A témák abban a sorrendben jöjjenek, ahogy először előfordulnak.
- A `.tmp` végű fájlok és a `$titok` nevű fájl nem kerülhet egyik commitba sem.
- Amelyik témához így egyetlen fájl sem marad, abból ne legyen commit.

A program végén írd ki az eredményt erre: `$valtozasok`
"""
SOLUTION = """
def csomagol(valtozasok):
    commitok = {}
    for nev, tema in valtozasok:
        if nev.endswith(".tmp") or nev == "$titok":
            continue
        commitok.setdefault(tema, []).append(nev)
    return [(tema, sorted(fajlok)) for tema, fajlok in commitok.items()]


print(csomagol($valtozasok))
"""
WHY = """
Egy commit egy téma, ezért a téma a kulcs, a fájlok listája az érték. A szótár megőrzi, melyik kulcs került bele előbb, így a sorrend magától jó lesz.

A kihagyás a csoportosítás **előtt** áll. Ha csak a végén szűrnél, a csupa kihagyott fájlból álló témák üres commitként megmaradnának.

A valódi Gitben a kihagyás a `.gitignore` dolga, a csoportosítás viszont a tiéd: a gép nem tudja, melyik fájl melyik gondolathoz tartozik.
"""
MISTAKES = [
    (
        "Az üres téma is bekerül, mert a csoport előbb jön létre, mint ahogy a kihagyás dönt.",
        """
def csomagol(valtozasok):
    commitok = {}
    for nev, tema in valtozasok:
        fajlok = commitok.setdefault(tema, [])
        if not (nev.endswith(".tmp") or nev == "$titok"):
            fajlok.append(nev)
    return [(tema, sorted(fajlok)) for tema, fajlok in commitok.items()]


print(csomagol($valtozasok))
""",
    ),
    (
        "A bizalmas fájlt is becsomagolja.",
        """
def csomagol(valtozasok):
    commitok = {}
    for nev, tema in valtozasok:
        if nev.endswith(".tmp"):
            continue
        commitok.setdefault(tema, []).append(nev)
    return [(tema, sorted(fajlok)) for tema, fajlok in commitok.items()]


print(csomagol($valtozasok))
""",
    ),
    (
        "A témákat is betűrendbe teszi, pedig az előfordulás sorrendje kell.",
        """
def csomagol(valtozasok):
    commitok = {}
    for nev, tema in valtozasok:
        if nev.endswith(".tmp") or nev == "$titok":
            continue
        commitok.setdefault(tema, []).append(nev)
    return [(tema, sorted(fajlok)) for tema, fajlok in sorted(commitok.items())]


print(csomagol($valtozasok))
""",
    ),
]

TOPICS = ["Lisszabon", "Porto", "vonatút", "receptek", "fejléc"]
FILES = ["azulejo.md", "borito.css", "folyo.md", "kave.md", "part.md", "sutik.md", "terkep.md"]
SECRETS = ["foglalas.txt", "jelszo.txt", "utlevel.txt"]


def make(rng):
    x, y, z = rng.sample(TOPICS, 3)
    a, b, c, d = rng.sample(FILES, 4)
    secret = rng.choice(SECRETS)
    changes = [(d, y), (a, x), (secret, x), (b, y), ("vazlat.tmp", z), (c, x)]
    return {"titok": secret, "valtozasok": changes}


def cases(rng, v):
    secret = v["titok"]
    groups = [
        v["valtozasok"],
        [],
        [("a.tmp", "Porto"), (secret, "Porto")],
        [("a.md", "Porto"), ("b.md", "Azori"), ("0.md", "Porto")],
        [(secret + ".md", "Porto"), ("tmp.md", "Porto")],
        [("a.tmp", "Porto"), ("b.md", "Azori"), ("c.md", "Porto")],
    ]
    return [{"call": f"csomagol({group!r})"} for group in groups]
