TITLE = "Milyen esetekkel próbálnád ki?"
CHAPTER = "D2"
OBJECTIVES = "D2.o2 D2.o4"

TASK = """
Egy síterep napijegyének ára a leírás szerint: *$gyerek éves kor alatt ingyenes. $gyerek éves kortól, de $felnott éves kor alatt $kicsi forint. $felnott éves kortól $nagy forint.* Az életkor egész szám, 0 vagy több.

Az árat számoló függvényt más írja meg. Te írj egy `esetek()` függvényt, amely a kipróbálandó esetek listáját adja vissza; egy eset egy pár: életkor és a várt ár. Az ellenőrzés jó és hibás árszámítót is kipróbál velük: a jónál minden esetnek stimmelnie kell, a hibásaknál legalább egynek nem.

A program végén írd ki, hány eseted van.
"""
SOLUTION = """
def esetek():
    return [
        (0, 0),
        ($gyerek - 1, 0),
        ($gyerek, $kicsi),
        ($felnott - 1, $kicsi),
        ($felnott, $nagy),
        (80, $nagy),
    ]


print(len(esetek()))
"""
WHY = """
Két határ van, mindkettőnél két szomszédos érték kell: az utolsó, amelyik még a régi csoportba tartozik, és az első, amelyik már az újba. A „kor alatt” a határt nem tartalmazza, a „kortól” igen.

A várt ár a leírásból jön. Ha valaki a kész program kimenetéből másolná be, a teszt a hibás árat is jónak tartaná.
"""
MISTAKES = [
    (
        "Csak a csoportok közepéről választott, a határokat nem próbálja ki.",
        """
def esetek():
    return [
        (0, 0),
        (1, 0),
        ($gyerek + 1, $kicsi),
        ($felnott - 2, $kicsi),
        (30, $nagy),
        (80, $nagy),
    ]


print(len(esetek()))
""",
    ),
    (
        "A felső határnak csak az egyik oldalát nézi, ezért átengedi azt, aki egy évvel tovább adja a gyerekárat.",
        """
def esetek():
    return [
        (0, 0),
        ($gyerek - 1, 0),
        ($gyerek, $kicsi),
        ($felnott - 1, $kicsi),
        (80, $nagy),
    ]


print(len(esetek()))
""",
    ),
    (
        "Az „alatt” szót a határral együtt értette, ezért a jó árszámítót hibásnak mondja.",
        """
def esetek():
    return [
        (0, 0),
        ($gyerek - 1, 0),
        ($gyerek, 0),
        ($felnott - 1, $kicsi),
        ($felnott, $nagy),
        (80, $nagy),
    ]


print(len(esetek()))
""",
    ),
]


def make(rng):
    child, small = rng.choice([4, 5, 6, 7]), rng.randrange(3500, 6000, 500)
    return {"gyerek": child, "felnott": rng.choice([14, 16, 18, 19]), "kicsi": small, "nagy": small + rng.choice([3000, 4000, 5000])}


def cases(rng, v):
    a, b, p, q = v["gyerek"], v["felnott"], v["kicsi"], v["nagy"]

    def price(low="<", high="<", first=0):
        return f"{first} if kor {low} {a} else {p} if kor {high} {b} else {q}"

    formulas = [
        price(),
        price(low="<="),
        price(high="<="),
        price(low="+ 1 <"),
        price(high="+ 1 <"),
        price(first=p),
        f"0 if kor < {a} else {p}",
        f"0 if kor < {a} else {q}",
    ]
    return [{"call": f"all((lambda kor: {f})(kor) == ar for kor, ar in esetek())"} for f in formulas]
