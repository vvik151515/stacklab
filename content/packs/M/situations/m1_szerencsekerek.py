TITLE = "Igazságos-e a szerencsekerék?"
CHAPTER = "M1"
OBJECTIVES = "M1.o3"

TASK = """
Egy falunapon a szerencsekerék szeletei különböző szélesek: a nagyobb szeletnek arányosan gyakrabban kell nyernie. A szervezők felírták a pörgetések eredményét, és kíváncsiak, melyik szelet lóg ki a legjobban.

Írj egy `legnagyobb_elteres(szeletek, porgetesek)` függvényt. A `szeletek` szótár: nyeremény → a szelet szélessége; a `porgetesek` a kijött nyeremények listája, legalább egy elemmel. Minden szeletre számold ki, hányszor **kellett volna** kijönnie a szélessége alapján, és hányszor jött ki valójában. Annak a szeletnek a nevét add vissza, amelynél a két szám különbsége a legnagyobb, akármelyik irányba. Egyenlőségnél a szótárban előbb álló nyer.

A program végén írd ki az eredményt erre: szeletek `$szeletek`, pörgetések `$porgetesek`.
"""
SOLUTION = """
def legnagyobb_elteres(szeletek, porgetesek):
    osszes = sum(szeletek.values())
    elteresek = {}
    for nev, szelesseg in szeletek.items():
        vart = len(porgetesek) * szelesseg / osszes
        elteresek[nev] = abs(porgetesek.count(nev) - vart)
    return max(elteresek, key=lambda nev: elteresek[nev])


print(legnagyobb_elteres($szeletek, $porgetesek))
"""
WHY = """
A súlyozott sorsolás ígérete az, hogy mindenki a súlya arányában jön ki. A várt darabszám ezért: a pörgetések száma szorozva a szelet részével az egészből. A szelet része a szélessége osztva az összes szélességgel.

Az eltérés lehet túl sok és túl kevés is, ezért kell az `abs`. Aki nullaszor jött ki, az is szerepel a számításban: a széles szelet, amely soha nem nyert, a leggyanúsabb.

Ez ugyanaz a próba, amellyel a saját sorsoló függvényedet ellenőrzöd. Kevés pörgetésnél nagy eltérés véletlenül is adódik, ezért komoly ítélethez több száz kell.
"""
MISTAKES = [
    (
        "Úgy számol, mintha minden szeletnek ugyanannyiszor kellene kijönnie.",
        """
def legnagyobb_elteres(szeletek, porgetesek):
    vart = len(porgetesek) / len(szeletek)
    elteresek = {nev: abs(porgetesek.count(nev) - vart) for nev in szeletek}
    return max(elteresek, key=lambda nev: elteresek[nev])

print(legnagyobb_elteres($szeletek, $porgetesek))
""",
    ),
    (
        "Csak a túl gyakori szeletet veszi észre, a túl ritkát nem.",
        """
def legnagyobb_elteres(szeletek, porgetesek):
    osszes = sum(szeletek.values())
    elteresek = {}
    for nev, szelesseg in szeletek.items():
        elteresek[nev] = porgetesek.count(nev) - len(porgetesek) * szelesseg / osszes
    return max(elteresek, key=lambda nev: elteresek[nev])

print(legnagyobb_elteres($szeletek, $porgetesek))
""",
    ),
]

NYEREMENY = ["matrica", "léggömb", "labda", "plüssmaci", "nyalóka", "sapka"]


def make(rng):
    a, b, c = rng.sample(NYEREMENY, 3)
    szeletek = {a: rng.randint(5, 6), b: rng.randint(2, 3), c: 1}
    porgetesek = [a] * rng.randint(2, 3) + [b] * rng.randint(4, 5) + [c] * rng.randint(2, 4)
    rng.shuffle(porgetesek)
    return {"szeletek": szeletek, "porgetesek": porgetesek}


def cases(rng, v):
    groups = [
        (v["szeletek"], v["porgetesek"]),
        ({"a": 8, "b": 1, "c": 1}, ["b", "b", "b", "b", "b", "c", "c", "c", "c", "c"]),
        ({"a": 8, "b": 1, "c": 1}, ["a"] * 8 + ["b"] * 2),
        ({"a": 1, "b": 1}, ["a", "a", "a", "b"]),
        ({"a": 3, "b": 1}, ["a", "a", "a", "b"]),
        ({"a": 1, "b": 6, "c": 1}, ["a", "c", "a", "c", "a", "c", "a", "c"]),
    ]
    return [{"call": f"legnagyobb_elteres({', '.join(repr(arg) for arg in args)})"} for args in groups]
