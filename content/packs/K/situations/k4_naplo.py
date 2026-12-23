TITLE = "Javítások nyoma"
CHAPTER = "K4"
OBJECTIVES = "K4.o3"

TASK = """
Egy tűzijátékboltban a pénztárprogram előzményét nézik át. Minden commit egy pár: az üzenet és a módosított fájlok listája.

Írj egy `gyanus(commitok)` függvényt. Csak a `Javítás` kezdetű commitokat nézze. Teszt az a fájl, amelynek a neve `teszt_` kezdetű. Az eredmény párok listája, az előzmény sorrendjében:

- `(üzenet, "nincs teszt")`, ha a javításhoz nem tartozik tesztfájl;
- `(üzenet, "csak teszt")`, ha tesztfájl van benne, de más nincs.

A többi javítás kimarad. A program végén írd ki az eredményt erre: `$commitok`
"""
SOLUTION = """
def gyanus(commitok):
    lista = []
    for uzenet, fajlok in commitok:
        if not uzenet.startswith("Javítás"):
            continue
        tesztek = [nev for nev in fajlok if nev.startswith("teszt_")]
        if not tesztek:
            lista.append((uzenet, "nincs teszt"))
        elif len(tesztek) == len(fajlok):
            lista.append((uzenet, "csak teszt"))
    return lista


print(gyanus($commitok))
"""
WHY = """
A bizonyított javítás commitjában együtt van a program és a teszteset. Ha az egyik hiányzik, utólag nem lehet két futtatással ellenőrizni.

A fájlnevekből csak a **gyanú** derül ki. Hogy a teszt az előző változaton tényleg elbukik-e, azt le kell futtatni. A névből következtető ellenőrzés arra jó, hogy megmondja, hol érdemes kezdeni.

Az üres fájllista `"nincs teszt"`: ezért kell előbb azt nézni, van-e teszt, és csak utána azt, hogy más is van-e.
"""
MISTAKES = [
    (
        "Minden commitot vizsgál, nem csak a javításokat.",
        """
def gyanus(commitok):
    lista = []
    for uzenet, fajlok in commitok:
        tesztek = [nev for nev in fajlok if nev.startswith("teszt_")]
        if not tesztek:
            lista.append((uzenet, "nincs teszt"))
        elif len(tesztek) == len(fajlok):
            lista.append((uzenet, "csak teszt"))
    return lista


print(gyanus($commitok))
""",
    ),
    (
        "Azokat a javításokat nem veszi észre, amelyekben csak teszt van.",
        """
def gyanus(commitok):
    lista = []
    for uzenet, fajlok in commitok:
        if not uzenet.startswith("Javítás"):
            continue
        tesztek = [nev for nev in fajlok if nev.startswith("teszt_")]
        if not tesztek:
            lista.append((uzenet, "nincs teszt"))
    return lista


print(gyanus($commitok))
""",
    ),
    (
        "A teszt szót a név bármely részén elfogadja, így egy kontesztek.py is tesztnek számít.",
        """
def gyanus(commitok):
    lista = []
    for uzenet, fajlok in commitok:
        if not uzenet.startswith("Javítás"):
            continue
        tesztek = [nev for nev in fajlok if "teszt" in nev]
        if not tesztek:
            lista.append((uzenet, "nincs teszt"))
        elif len(tesztek) == len(fajlok):
            lista.append((uzenet, "csak teszt"))
    return lista


print(gyanus($commitok))
""",
    ),
]


def make(rng):
    parts = rng.sample(["áfa", "kerekítés", "visszajáró", "kedvezmény", "nyugta", "készlet"], 4)
    rows = [
        (f"Javítás: {parts[0]}", ["penztar.py", "teszt_penztar.py"]),
        (f"Javítás: {parts[1]}", ["penztar.py", "protesztek.py"]),
        (f"Javítás: {parts[2]}", ["teszt_penztar.py"]),
        (f"Új: {parts[3]}", ["penztar.py"]),
    ]
    rng.shuffle(rows)
    return {"commitok": rows}


def cases(rng, v):
    groups = [
        v["commitok"],
        [],
        [("Javítás: a", [])],
        [("Javítás: a", ["a.py"]), ("Kis Javítás", ["a.py"])],
        [("Javítás: b", ["teszt_a.py", "teszt_b.py"]), ("Javítás: a", ["regi_teszt_a.py"])],
        [("Javítás: a", ["a.py", "b.py", "teszt_a.py"]), ("Teszt", ["teszt_a.py"])],
    ]
    return [{"call": f"gyanus({group!r})"} for group in groups]
