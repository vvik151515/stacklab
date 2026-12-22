TITLE = "Mennyi ideig futott a mentés?"
CHAPTER = "P5"
OBJECTIVES = "P5.o1 P5.o4"

TASK = """
A mentőszerver naplója minden futás hosszát másodpercben adja meg. A jelentésben ez olvashatatlan, ezért át kell alakítani.

Írj egy `idotartam(mp)` függvényt, amely **visszaad** egy szöveget `óra:perc:másodperc` alakban. A perc és a másodperc mindig két számjegy, az óra annyi, amennyi: $minta_mp másodperc például `$minta`. Az óra egy napnál hosszabb futásnál is nőhet tovább.

A program végén írd ki a $mp másodperces futás hosszát. Az ellenőrzés más értékekkel is meghívja a függvényt.
"""
SOLUTION = """
def idotartam(mp):
    ora = mp // 3600
    perc = mp % 3600 // 60
    return f"{ora}:{perc:02d}:{mp % 60:02d}"


print(idotartam($mp))
"""
WHY = """
A függvény csak átalakít, nem ír ki semmit, ezért a szöveg ugyanúgy kerülhet a képernyőre, mint egy e-mailbe vagy egy táblázatba.

A perceket az egész órák után **maradó** másodpercekből kell számolni: ezt adja a `mp % 3600`. A két számjegyet a `:02d` formátum biztosítja. Érdemes külön kipróbálni a 0, az 59, a 60 és a 3600 értéket: ezeknél szokott elcsúszni.
"""
MISTAKES = [
    (
        "A függvény kiírja a szöveget, de nem adja vissza, ezért a hívás értéke `None`.",
        """
def idotartam(mp):
    ora = mp // 3600
    perc = mp % 3600 // 60
    print(f"{ora}:{perc:02d}:{mp % 60:02d}")

idotartam($mp)
""",
    ),
    (
        "A perc az összes percet mutatja, nem az egész órák után maradókat.",
        """
def idotartam(mp):
    return f"{mp // 3600}:{mp // 60:02d}:{mp % 60:02d}"

print(idotartam($mp))
""",
    ),
    (
        "Az egyjegyű perc és másodperc elé nem kerül nulla.",
        """
def idotartam(mp):
    return f"{mp // 3600}:{mp % 3600 // 60}:{mp % 60}"

print(idotartam($mp))
""",
    ),
    (
        "A függvény mindig ugyanazt a futást alakítja át, nem azt, amelyet paraméterben kap.",
        """
hossz = $mp

def idotartam(mp):
    return f"{hossz // 3600}:{hossz % 3600 // 60:02d}:{hossz % 60:02d}"

print(idotartam(hossz))
""",
    ),
]


def _text(s):
    return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"


def make(rng):
    sample = rng.randint(1, 3) * 3600 + rng.randint(1, 9) * 60 + rng.randint(1, 9)
    mp = rng.randint(2, 9) * 3600 + rng.randint(10, 59) * 60 + rng.randint(10, 59)
    return {"mp": mp, "minta_mp": sample, "minta": _text(sample)}


def cases(rng, v):
    values = [v["mp"], 0, 59, 60, 3600, 3599, rng.randint(1, 9) * 3600 + rng.randint(1, 9), 90061 + rng.randint(0, 5)]
    return [{"call": f"idotartam({x})"} for x in values]
