TITLE = "Mikor drágult meg?"
CHAPTER = "O7a"
OBJECTIVES = "O7a.o3"

TASK = """
Egy társasjátékbolt az árait Gitben tartja. Az előzményeket egy program párok listájává alakította, a **legrégebbi elöl**: a commit azonosítója és az akkori árak szótára.

Írj egy `valtozasok(elozmeny, nev)` függvényt, amely megadja, melyik commitok változtattak az adott játék árán. Az eredmény hármasok listája: azonosító, régi ár, új ár. Ha a játék még nem vagy már nem szerepel az árak között, az ára `None`. Az első commit előtt még semmi nem volt.

A program végén írd ki ennek a változásait: `$nev`. Az előzmény: `$elozmeny`.
"""
SOLUTION = """
def valtozasok(elozmeny, nev):
    talalat = []
    elozo = None
    for azonosito, arak in elozmeny:
        most = arak.get(nev)
        if most != elozo:
            talalat.append((azonosito, elozo, most))
        elozo = most
    return talalat


print(valtozasok($elozmeny, "$nev"))
"""
WHY = """
Egy commit teljes állapotot tárol, nem változást. Hogy mi **változott**, az két egymást követő állapotból derül ki: ezt teszi a `git diff` és a `git show` is.

Az előző árat minden körben meg kell jegyezni, akkor is, ha nem volt eltérés. A `None` kezdőérték miatt az első felvétel is változásnak számít, a törlés pedig külön feltétel nélkül kijön.
"""
MISTAKES = [
    (
        "Az első árhoz hasonlít az előző commit helyett, ezért a változatlan commitokat is felsorolja.",
        """
def valtozasok(elozmeny, nev):
    talalat = []
    elozo = None
    for azonosito, arak in elozmeny:
        most = arak.get(nev)
        if most != elozo:
            talalat.append((azonosito, elozo, most))
        if elozo is None:
            elozo = most
    return talalat


print(valtozasok($elozmeny, "$nev"))
""",
    ),
    (
        "Az új játék felvételét nem tekinti változásnak.",
        """
def valtozasok(elozmeny, nev):
    talalat = []
    elozo = None
    for azonosito, arak in elozmeny:
        most = arak.get(nev)
        if elozo is not None and most != elozo:
            talalat.append((azonosito, elozo, most))
        elozo = most
    return talalat


print(valtozasok($elozmeny, "$nev"))
""",
    ),
    (
        "Ha a játék kikerül az árak közül, azt nem veszi észre.",
        """
def valtozasok(elozmeny, nev):
    talalat = []
    elozo = None
    for azonosito, arak in elozmeny:
        most = arak.get(nev)
        if most is not None and most != elozo:
            talalat.append((azonosito, elozo, most))
        elozo = most
    return talalat


print(valtozasok($elozmeny, "$nev"))
""",
    ),
]


GAMES = ["Sakk", "Memória", "Dominó", "Malom", "Puzzle"]


def make(rng):
    a, b = rng.sample(GAMES, 2)
    p, q = rng.randrange(1990, 5990, 500), rng.randrange(1990, 5990, 500)
    up = p + rng.choice([300, 500, 700])
    states = [{a: p}, {a: p, b: q}, {a: up, b: q}, {a: up, b: q - 200}]
    ids = rng.sample(["a1f", "b72", "c09", "d5e", "e13", "f40"], 4)
    return {"nev": a, "elozmeny": list(zip(ids, states, strict=True))}


def cases(rng, v):
    history = v["elozmeny"]
    other = [n for n in history[-1][1] if n != v["nev"]][0]
    more = [("x1", {"Go": 9000}), ("x2", {}), ("x3", {"Go": 9000}), ("x4", {"Go": 9500}), ("x5", {"Go": 9000})]
    calls = [(history, v["nev"]), (history, other), (history, "Nincs ilyen"), (more, "Go"), ([], "Go")]
    return [{"call": f"valtozasok({h!r}, {n!r})"} for h, n in calls]
