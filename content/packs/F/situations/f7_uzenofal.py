TITLE = "Üzenetek egyetlen sorban"
CHAPTER = "F7"
OBJECTIVES = "F7.o2"

TASK = """
Egy társasház üzenőfala minden üzenetet egy sorban tárol: dátum, küldő, szöveg, pontosvesszővel elválasztva. A szövegben is lehet pontosvessző.

Írj egy `felbont(sorok)` függvényt, amely a sorokból `(küldő, szöveg)` párok listáját adja vissza. Amelyik sorban nincs meg mind a három rész, az maradjon ki. A küldő és a szöveg széleiről a szóközöket vedd le.

A vágáshoz ezt a leírást találtad. A `maxsplit` argumentumot eddig nem használtuk:

> **str.split(sep=None, maxsplit=-1)** Return a list of the words in the string, using *sep* as the delimiter string. If *maxsplit* is given, at most *maxsplit* splits are done (thus, the list will have at most `maxsplit+1` elements). If *maxsplit* is not specified or `-1`, then there is no limit on the number of splits.

A program végén írd ki az eredményt ezekre a sorokra: `$sorok`
"""
SOLUTION = """
def felbont(sorok):
    lista = []
    for sor in sorok:
        reszek = sor.split(";", 2)
        if len(reszek) == 3:
            lista.append((reszek[1].strip(), reszek[2].strip()))
    return lista


print(felbont($sorok))
"""
WHY = """
Három rész kell, tehát **két vágás**: `maxsplit=2`. A leírás zárójeles mondata éppen erre figyelmeztet: az elemek száma eggyel több, mint a vágásoké.

A harmadik rész így egyben marad, akárhány pontosvessző van benne. A hiányos sornál a lista rövidebb, ezt a hossz vizsgálata szűri ki.

Ha nem voltál biztos a „vágások” és az „elemek” közti különbségben, egyetlen kísérlet eldöntötte volna: `"a;b;c;d".split(";", 2)`.
"""
MISTAKES = [
    (
        "Három vágást engedett három rész helyett, ezért a szöveg az első pontosvesszőjénél kettéesik.",
        """
def felbont(sorok):
    lista = []
    for sor in sorok:
        reszek = sor.split(";", 3)
        if len(reszek) >= 3:
            lista.append((reszek[1].strip(), reszek[2].strip()))
    return lista

print(felbont($sorok))
""",
    ),
    (
        "Korlát nélkül vág, és csak a pontosan háromrészes sorokat tartja meg, így a pontosvesszős üzenetek elvesznek.",
        """
def felbont(sorok):
    lista = []
    for sor in sorok:
        reszek = sor.split(";")
        if len(reszek) == 3:
            lista.append((reszek[1].strip(), reszek[2].strip()))
    return lista

print(felbont($sorok))
""",
    ),
    (
        "A dátumot és a küldőt adja vissza a küldő és a szöveg helyett.",
        """
def felbont(sorok):
    lista = []
    for sor in sorok:
        reszek = sor.split(";", 2)
        if len(reszek) == 3:
            lista.append((reszek[0].strip(), reszek[1].strip()))
    return lista

print(felbont($sorok))
""",
    ),
]


def make(rng):
    a, b, c = rng.sample(["Éva", "Bence", "Réka", "Tamás", "Luca", "Gergő"], 3)
    day = rng.randint(1, 26)
    thing = rng.choice(["lift", "kapu", "lámpa", "postaláda"])
    return {
        "sorok": [
            f"2027-03-{day:02};{a};Nem működik a {thing}; ki tud szerelőt?",
            f"2027-03-{day + 1:02}; {b} ;Holnap jön a szerelő; 9-kor; csengessetek",
            f"2027-03-{day + 2:02};{c}",
            f"2027-03-{day + 2:02};{c};Köszönöm!",
        ]
    }


def cases(rng, v):
    calls = [v["sorok"], ["d;k;"], ["d;k;;"], ["", "d", "d;k"], [], ["d; k ; a;b;c;d "]]
    return [{"call": f"felbont({lines!r})"} for lines in calls]
