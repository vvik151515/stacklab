TITLE = "A teszt szólt. Ki tévedett?"
CHAPTER = "D2"
OBJECTIVES = "D2.o1"

TASK = """
Egy csillagvizsgáló jegyárait program számolja, és tesztek őrzik. Egy éjszaka több teszt is elbukott. Az üzenetek alakja mindig ez:

`"$minta"`

Az elején az áll, melyik eset volt. A `leiras` szótár megadja, mennyi a **helyes** ár az egyes esetekben, szövegként.

Írj egy `ki_hibazott(uzenet, leiras)` függvényt, amely megmondja, hol a hiba:

- `"program"`: a teszt jót várt, a program adott rosszat;
- `"teszt"`: a program jó értéket adott, a várt érték téves;
- `"mindkettő"`: egyik sem egyezik a leírással.

A program végén írd ki az eredményt mindegyik üzenetre: `$uzenetek`. A leírás: `$leiras`
"""
SOLUTION = """
def ki_hibazott(uzenet, leiras):
    be, tobbi = uzenet.split(": ")
    vart, kapott = tobbi.split(" kellene, de ")
    kapott = kapott[: -len(" lett")]
    helyes = leiras[be]
    if vart == helyes:
        return "program"
    if kapott == helyes:
        return "teszt"
    return "mindkettő"


for uzenet in $uzenetek:
    print(ki_hibazott(uzenet, $leiras))
"""
WHY = """
Az elbukott tesztnek mindig két gyanúsítottja van. Az üzenetből csak az derül ki, hogy a program és az elvárás **eltér**; hogy melyiknek van igaza, azt a leírás dönti el.

Mivel a teszt elbukott, a várt és a kapott érték nem lehet egyforma. Ezért legfeljebb az egyik egyezhet a leírással, és két összehasonlítás elég.

A „mindkettő” esetet könnyű kihagyni, pedig előfordul: ha megváltozott az ár, és sem a programot, sem a tesztet nem írták át.
"""
MISTAKES = [
    (
        "Mindig a programot okolja.",
        """
def ki_hibazott(uzenet, leiras):
    be, tobbi = uzenet.split(": ")
    vart, kapott = tobbi.split(" kellene, de ")
    kapott = kapott[: -len(" lett")]
    helyes = leiras[be]
    if vart != kapott:
        return "program"
    return "teszt"


for uzenet in $uzenetek:
    print(ki_hibazott(uzenet, $leiras))
""",
    ),
    (
        "Felcserélte a várt és a kapott értéket: a „kellene” előtt áll, amit a teszt várt.",
        """
def ki_hibazott(uzenet, leiras):
    be, tobbi = uzenet.split(": ")
    vart, kapott = tobbi.split(" kellene, de ")
    kapott = kapott[: -len(" lett")]
    helyes = leiras[be]
    if vart == helyes:
        return "teszt"
    if kapott == helyes:
        return "program"
    return "mindkettő"


for uzenet in $uzenetek:
    print(ki_hibazott(uzenet, $leiras))
""",
    ),
    (
        "Két lehetőségben gondolkodik, és azt a tesztet hibáztatja, amelynél a program is téved.",
        """
def ki_hibazott(uzenet, leiras):
    be, tobbi = uzenet.split(": ")
    vart, kapott = tobbi.split(" kellene, de ")
    kapott = kapott[: -len(" lett")]
    helyes = leiras[be]
    if vart == helyes:
        return "program"
    return "teszt"


for uzenet in $uzenetek:
    print(ki_hibazott(uzenet, $leiras))
""",
    ),
]

VISITORS = ["6 éves", "12 éves", "17 éves", "18 éves", "40 éves", "65 éves", "70 éves"]


def make(rng):
    names = rng.sample(VISITORS, 3)
    prices = [str(rng.randrange(900, 3000, 100)) for _ in names]
    right = dict(zip(names, prices, strict=True))
    off = [str(int(p) + 100 * rng.choice([1, 2, 5])) for p in prices]
    texts = [
        f"{names[0]}: {prices[0]} kellene, de {off[0]} lett",
        f"{names[1]}: {off[1]} kellene, de {prices[1]} lett",
        f"{names[2]}: {off[2]} kellene, de {int(off[2]) + 300} lett",
    ]
    rng.shuffle(texts)
    return {"leiras": right, "uzenetek": texts, "minta": "18 éves: 2400 kellene, de 1200 lett"}


def cases(rng, v):
    calls = [(text, v["leiras"]) for text in v["uzenetek"]]
    calls += [
        ("5 éves: 0 kellene, de 900 lett", {"5 éves": "0"}),
        ("5 éves: 900 kellene, de 0 lett", {"5 éves": "0"}),
        ("5 éves: 0 kellene, de None lett", {"5 éves": "900"}),
    ]
    return [{"call": f"ki_hibazott({text!r}, {right!r})"} for text, right in calls]
