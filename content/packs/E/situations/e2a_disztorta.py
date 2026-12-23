TITLE = "Három rokon, egy torta"
CHAPTER = "E2a"
OBJECTIVES = "E2a.o1"

TASK = """
Egy cukrász rendelőprogramot kér, de a család három tagja mást-mást írt neki. A kívánságok hármasok listája: ki kéri, miről van szó, és mit szeretne.

Írj egy `tisztazando(kivansagok)` függvényt, amely megadja, miben **nem** egyeznek meg. Az eredmény párok listája: a téma és az eltérő kívánságok listája. A témák is, a kívánságok is az első előfordulás sorrendjében álljanak, ismétlés nélkül. Amiről mindenki ugyanazt mondta, vagy csak egyvalaki nyilatkozott, az nem kerül bele.

A program végén írd ki, mit kell tisztázni ebben: `$kivansagok`
"""
SOLUTION = """
def tisztazando(kivansagok):
    temak = {}
    for ki, tema, kivansag in kivansagok:
        if tema not in temak:
            temak[tema] = []
        if kivansag not in temak[tema]:
            temak[tema].append(kivansag)
    vitas = []
    for tema, valtozatok in temak.items():
        if len(valtozatok) > 1:
            vitas.append((tema, valtozatok))
    return vitas


print(tisztazando($kivansagok))
"""
WHY = """
Ha egy kérés többféleképpen érthető, a kész program valamelyiket választja, és utólag derül ki, hogy nem azt. Olcsóbb előre összegyűjteni, hol nincs megegyezés.

A csoportosításhoz szótár kell: téma → eddig hallott kívánságok. Az ismétlődőt nem vesszük fel újra, így a lista hossza megmondja, hányféle elképzelés van.

A halmaz is kiszűrné az ismétlést, de a sorrendet nem őrizné meg.
"""
MISTAKES = [
    (
        "Azt is vitásnak veszi, amit ketten ugyanúgy kértek.",
        """
def tisztazando(kivansagok):
    temak = {}
    for ki, tema, kivansag in kivansagok:
        if tema not in temak:
            temak[tema] = []
        temak[tema].append(kivansag)
    vitas = []
    for tema, valtozatok in temak.items():
        if len(valtozatok) > 1:
            vitas.append((tema, valtozatok))
    return vitas


print(tisztazando($kivansagok))
""",
    ),
    (
        "Minden témát kiír, azt is, amelyikről megegyeztek.",
        """
def tisztazando(kivansagok):
    temak = {}
    for ki, tema, kivansag in kivansagok:
        if tema not in temak:
            temak[tema] = []
        if kivansag not in temak[tema]:
            temak[tema].append(kivansag)
    vitas = []
    for tema, valtozatok in temak.items():
        if len(valtozatok) >= 1:
            vitas.append((tema, valtozatok))
    return vitas


print(tisztazando($kivansagok))
""",
    ),
    (
        "A sorrendet betűrendre cseréli.",
        """
def tisztazando(kivansagok):
    temak = {}
    for ki, tema, kivansag in kivansagok:
        if tema not in temak:
            temak[tema] = []
        if kivansag not in temak[tema]:
            temak[tema].append(kivansag)
    vitas = []
    for tema, valtozatok in temak.items():
        if len(valtozatok) > 1:
            vitas.append((tema, sorted(valtozatok)))
    return sorted(vitas)


print(tisztazando($kivansagok))
""",
    ),
]

WISHES = {
    "íz": ["citrom", "csoki", "málna"],
    "méret": ["8 szelet", "12 szelet", "20 szelet"],
    "felirat": ["Boldog születésnapot!", "Éljen Dóri!", "nem kell"],
    "gyertya": ["10 darab", "1 darab", "nem kell"],
}
PEOPLE = ["Ági", "Bence", "Dóri"]


def make(rng):
    topics = rng.sample(sorted(WISHES), 3)
    agreed = rng.choice(topics)
    rows = []
    for topic in topics:
        options = rng.sample(WISHES[topic], 2)
        for i, who in enumerate(PEOPLE):
            rows.append((who, topic, options[0] if topic == agreed or i < 2 else options[1]))
    rng.shuffle(rows)
    return {"kivansagok": rows}


def cases(rng, v):
    groups = [
        v["kivansagok"],
        [],
        [("a", "íz", "csoki")],
        [("a", "íz", "csoki"), ("b", "íz", "csoki")],
        [("a", "íz", "csoki"), ("a", "íz", "alma")],
        [("a", "z", "2"), ("b", "k", "9"), ("c", "k", "1"), ("d", "z", "1"), ("e", "z", "2")],
    ]
    return [{"call": f"tisztazando({group!r})"} for group in groups]
