TITLE = "A hatástalan kiegészítők"
CHAPTER = "D1"
OBJECTIVES = "D1.o4"

TASK = """
Egy játékhoz kiegészítők tölthetők le. Mindegyik lecserél néhány fájlt, például egy képet vagy egy hangot. Ha ugyanazt a fájlt többen is hozzák, a játék a listában **előbb** álló kiegészítőét használja, a többiét észre sem veszi. A játékosok ilyenkor azt írják: „feltettem, de nem csinál semmit”.

Írj egy `hatastalan(kiegeszitok)` függvényt. A `kiegeszitok` lista a játék keresési sorrendjében; minden eleme egy tuple: a kiegészítő neve és a fájljainak halmaza. Azoknak a nevét add vissza, eredeti sorrendben, amelyeknek **egyetlen** fájlját sem használja a játék. Akinek nincs is fájlja, az is hatástalan.

A program végén írd ki az eredményt erre: `$kiegeszitok`
"""
SOLUTION = """
def hatastalan(kiegeszitok):
    foglalt = set()
    nevek = []
    for nev, fajlok in kiegeszitok:
        if not fajlok - foglalt:
            nevek.append(nev)
        foglalt |= fajlok
    return nevek


print(hatastalan($kiegeszitok))
"""
WHY = """
Ugyanaz történik, mint a `PATH` mappáival: az első találat nyer, a későbbi azonos nevű fájl ott van, de rejtve marad.

A `foglalt` halmaz azokat a fájlokat gyűjti, amelyeket egy korábbi kiegészítő már megadott. Ha egy kiegészítő fájljaiból ezeket kivonva semmi sem marad, akkor semmit sem tesz hozzá.

Előfordulhat, hogy egy kiegészítőt nem egyetlen másik takar el, hanem több együtt: az egyik a képét, a másik a hangját. Ezért kell az összes korábbit együtt nézni, és nem párosával.
"""
MISTAKES = [
    (
        "Csak akkor veszi észre, ha egyetlen korábbi kiegészítő hozza az összes fájlját.",
        """
def hatastalan(kiegeszitok):
    nevek = []
    for hely, (nev, fajlok) in enumerate(kiegeszitok):
        for _, korabbi in kiegeszitok[:hely]:
            if fajlok <= korabbi:
                nevek.append(nev)
                break
    return nevek

print(hatastalan($kiegeszitok))
""",
    ),
    (
        "Azt is hatástalannak mondja, amelynek csak egyik fájlja van eltakarva.",
        """
def hatastalan(kiegeszitok):
    foglalt = set()
    nevek = []
    for nev, fajlok in kiegeszitok:
        if fajlok & foglalt or not fajlok:
            nevek.append(nev)
        foglalt |= fajlok
    return nevek

print(hatastalan($kiegeszitok))
""",
    ),
]

NEVEK = ["Őszi erdő", "Régi hangok", "Nagy betűk", "Éjszakai mód", "Víz alatt", "Rajzolt arcok"]


def make(rng):
    a, b, c, d = rng.sample(NEVEK, 4)
    kep, hang, betu = rng.choice(["fa.png", "haz.png"]), rng.choice(["lepes.mp3", "szel.mp3"]), "betu.ttf"
    # a list of lists of names would hide that a set has no order: written out in a fixed order
    return {"kiegeszitok": Rows([(a, [kep]), (b, [hang, betu]), (c, [hang, kep]), (d, [betu, "egbolt.png"])])}


class Rows(list):
    def __repr__(self):
        rows = [f"({name!r}, {{{', '.join(repr(f) for f in files)}}})" for name, files in self]
        return "[" + ", ".join(rows) + "]"


def cases(rng, v):
    groups = [
        v["kiegeszitok"],
        [("A", ["x"]), ("B", ["y"]), ("C", ["x", "y"])],
        [("A", ["x"]), ("B", ["x"]), ("C", ["x", "z"])],
        [("A", ["x", "y"]), ("B", ["y"]), ("C", ["x"])],
        [("A", ["x"])],
    ]
    calls = [{"call": f"hatastalan({Rows(group)!r})"} for group in groups]
    return [*calls, {"call": "hatastalan([])"}, {"call": "hatastalan([('A', set()), ('B', {'x'})])"}]
