TITLE = "Mit mondjon a teszt?"
CHAPTER = "D2"
OBJECTIVES = "D2.o1"

TASK = """
Írj egy `jelentes(fuggveny, esetek)` függvényt, amely kipróbál egy egyparaméteres függvényt. Az `esetek` párok listája: bemenet és várt érték. Az eredmény szövegek listája, minden **eltérő** esethez egy, a kapott sorrendben:

`"$minta: 5 kellene, de 4 lett"`

A bemenet és az értékek úgy jelenjenek meg, ahogy a Python-kódban írnád őket: a szöveg idézőjelek között. Ha minden eset jó, a lista üres.

A program végén írd ki, mit jelez a beépített `len` függvényről ezekkel az esetekkel: `$esetek`
"""
SOLUTION = """
def jelentes(fuggveny, esetek):
    sorok = []
    for be, vart in esetek:
        kapott = fuggveny(be)
        if kapott != vart:
            sorok.append(f"{be!r}: {vart!r} kellene, de {kapott!r} lett")
    return sorok


print(jelentes(len, $esetek))
"""
WHY = """
Az üzenet három dologra felel: **melyik** eset, **mit** vártál, **mit** kaptál. Ha bármelyik hiányzik, a hibakeresés azzal kezdődik, hogy újra lefuttatod a programot.

A `!r` nélkül a `"5"` és az `5` egyformán jelenne meg, és ezt olvasnád: *5 kellene, de 5 lett*.
"""
MISTAKES = [
    (
        "Az első eltérésnél megáll, a többit nem jelenti.",
        """
def jelentes(fuggveny, esetek):
    sorok = []
    for be, vart in esetek:
        kapott = fuggveny(be)
        if kapott != vart:
            sorok.append(f"{be!r}: {vart!r} kellene, de {kapott!r} lett")
            break
    return sorok


print(jelentes(len, $esetek))
""",
    ),
    (
        "Felcserélte a várt és a kapott értéket.",
        """
def jelentes(fuggveny, esetek):
    sorok = []
    for be, vart in esetek:
        kapott = fuggveny(be)
        if kapott != vart:
            sorok.append(f"{be!r}: {kapott!r} kellene, de {vart!r} lett")
    return sorok


print(jelentes(len, $esetek))
""",
    ),
    (
        "Az értékek idézőjel nélkül jelennek meg, így a szöveg és a szám nem különböztethető meg.",
        """
def jelentes(fuggveny, esetek):
    sorok = []
    for be, vart in esetek:
        kapott = fuggveny(be)
        if kapott != vart:
            sorok.append(f"{be!r}: {vart} kellene, de {kapott} lett")
    return sorok


print(jelentes(len, $esetek))
""",
    ),
]


WORDS = ["alma", "körte", "szilva", "barack", "meggy", "dió", "mandula"]


def make(rng):
    words = rng.sample(WORDS, 3)
    rows = [(words[0], len(words[0])), (words[1], len(words[1]) + rng.choice([-1, 1])), (words[2], len(words[2]) + 2), ("", 0)]
    rng.shuffle(rows)
    return {"minta": "'szék'".replace("szék", rng.choice(["asztal", "lámpa", "szék"])), "esetek": rows}


def cases(rng, v):
    return [
        {"call": f"jelentes(len, {v['esetek']!r})"},
        {"call": "jelentes(str, [(5, 5), (6, '6'), (7, 7)])"},
        {"call": "jelentes(lambda n: n * 2, [(1, 2), (2, 4)])"},
        {"call": "jelentes(lambda s: s.upper(), [('a', 'A'), ('b', 'b'), ('c', 'c')])"},
        {"call": "jelentes(abs, [])"},
        {"call": "jelentes(lambda n: None, [(0, 0)])"},
    ]
