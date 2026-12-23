TITLE = "Tényleg csak átalakítás?"
CHAPTER = "K4"
OBJECTIVES = "K4.o1"
KIND = "read"

TASK = """
Egy virágboltban átalakították az árszámoló függvényt. A commit üzenete: *„Átalakítás: az egységár külön változóban”*. Valaki a széleken összeveti a régit és az újat.

Olvasd el a programot, és írd le, mit ír ki. Ne futtasd.
"""
SOLUTION = """
def regi(darab):
    if darab >= $hatar:
        return darab * $olcso
    return darab * $ar


def uj(darab):
    egysegar = $ar
    if darab > $hatar:
        egysegar = $olcso
    return darab * egysegar


for darab in [0, 1, $hatar - 1, $hatar, $hatar + 1]:
    if regi(darab) != uj(darab):
        print(darab, regi(darab), uj(darab))
print("kész")
"""
WHY = """
Az átalakítás közben a `>=` jelből `>` lett. A két függvény egyetlen darabszámnál tér el: pontosan a határon. A ciklus csak az eltérést írja ki, ezért egy sor jelenik meg, utána a `kész`.

Ezért kerülnek a jellemző tesztbe a határ körüli értékek. A 0, az 1 és a nagy darabszám mindhárom rendben volna, és az átalakítás hibátlannak látszana.
"""
MISTAKES = [
    (
        "Nem vette észre a két jel különbségét, és szerinte a két függvény mindenhol egyezik.",
        """
def regi(darab):
    if darab >= $hatar:
        return darab * $olcso
    return darab * $ar


def uj(darab):
    egysegar = $ar
    if darab >= $hatar:
        egysegar = $olcso
    return darab * egysegar


for darab in [0, 1, $hatar - 1, $hatar, $hatar + 1]:
    if regi(darab) != uj(darab):
        print(darab, regi(darab), uj(darab))
print("kész")
""",
    ),
    (
        "A határ utáni darabszámnál várta az eltérést.",
        """
def regi(darab):
    if darab >= $hatar:
        return darab * $olcso
    return darab * $ar


def uj(darab):
    egysegar = $ar
    if darab > $hatar:
        egysegar = $olcso
    return darab * egysegar


for darab in [0, 1, $hatar - 1, $hatar, $hatar + 1]:
    if regi(darab) != uj(darab):
        print(darab + 1, regi(darab + 1), (darab + 1) * $ar)
print("kész")
""",
    ),
    (
        "Fordítva írta le a két összeget: az újat előre, a régit utána.",
        """
def regi(darab):
    if darab >= $hatar:
        return darab * $olcso
    return darab * $ar


def uj(darab):
    egysegar = $ar
    if darab > $hatar:
        egysegar = $olcso
    return darab * egysegar


for darab in [0, 1, $hatar - 1, $hatar, $hatar + 1]:
    if regi(darab) != uj(darab):
        print(darab, uj(darab), regi(darab))
print("kész")
""",
    ),
]


def make(rng):
    price = rng.choice([400, 500, 600, 700])
    return {"hatar": rng.randint(5, 12), "ar": price, "olcso": price - rng.choice([50, 100])}


def cases(rng, v):
    return [{}]
