TITLE = "A hétvége kikapcsolta a fűtést"
CHAPTER = "P10"
OBJECTIVES = "P10.o5 P6.o2"
KIND = "debug"

TASK = """
Egy fűtésvezérlő beállításait a `futes.toml` írja felül. Eddig jól működött. Amióta a tulajdonos csak a nappali hőfokot írta bele, a program `KeyError: 'ejjel'` hibával áll meg.

A fájl jó: a leírás szerint **bármelyik** érték elhagyható, és akkor a beépített marad. Javítsd ki a programot.
"""
STARTER = """
import tomllib

ALAP = {"nev": "$nev", "fok": {"nappal": $nappal, "ejjel": $ejjel}, "hetvege": {"nappal": $hetvege, "ejjel": $ejjel}}


def beallitas(sajat):
    kesz = dict(ALAP)
    kesz.update(sajat)
    return kesz


with open("futes.toml", "rb") as f:
    most = beallitas(tomllib.load(f))
print(most["nev"])
for mikor in ("fok", "hetvege"):
    print(mikor, most[mikor]["nappal"], most[mikor]["ejjel"])
"""
SOLUTION = """
import tomllib

ALAP = {"nev": "$nev", "fok": {"nappal": $nappal, "ejjel": $ejjel}, "hetvege": {"nappal": $hetvege, "ejjel": $ejjel}}


def beallitas(sajat):
    kesz = {}
    for kulcs, ertek in ALAP.items():
        if isinstance(ertek, dict):
            belso = dict(ertek)
            belso.update(sajat.get(kulcs, {}))
            kesz[kulcs] = belso
        else:
            kesz[kulcs] = sajat.get(kulcs, ertek)
    return kesz


with open("futes.toml", "rb") as f:
    most = beallitas(tomllib.load(f))
print(most["nev"])
for mikor in ("fok", "hetvege"):
    print(mikor, most[mikor]["nappal"], most[mikor]["ejjel"])
"""
WHY = """
A hibaüzenet az `ejjel` kulcsot hiányolja, pedig az alapértékek között ott van. Írasd ki a `most` szótárt: a `fok` értéke `{"nappal": …}`, az `ejjel` eltűnt belőle.

Az `update` a **legfelső** szinten dolgozik: a `fok` kulcshoz tartozó teljes belső szótárt lecseréli arra, ami a fájlban volt. A belső szótárakat külön kell kiegészíteni, mégpedig a másolatukon, hogy az `ALAP` ne változzon meg.
"""
MISTAKES = [
    (
        "A hiányzó értékre nullát ad. A program már nem áll meg, de éjjel nulla fokra fűt.",
        """
import tomllib

ALAP = {"nev": "$nev", "fok": {"nappal": $nappal, "ejjel": $ejjel}, "hetvege": {"nappal": $hetvege, "ejjel": $ejjel}}


def beallitas(sajat):
    kesz = dict(ALAP)
    kesz.update(sajat)
    return kesz


with open("futes.toml", "rb") as f:
    most = beallitas(tomllib.load(f))
print(most["nev"])
for mikor in ("fok", "hetvege"):
    print(mikor, most[mikor].get("nappal", 0), most[mikor].get("ejjel", 0))
""",
    ),
    (
        "Csak a `fok` belső értékeit pótolja. Ha a fájlban a hétvégéből hiányzik valami, ugyanaz a hiba jön vissza.",
        """
import tomllib

ALAP = {"nev": "$nev", "fok": {"nappal": $nappal, "ejjel": $ejjel}, "hetvege": {"nappal": $hetvege, "ejjel": $ejjel}}


def beallitas(sajat):
    kesz = dict(ALAP)
    kesz.update(sajat)
    kesz["fok"] = dict(ALAP["fok"])
    kesz["fok"].update(sajat.get("fok", {}))
    return kesz


with open("futes.toml", "rb") as f:
    most = beallitas(tomllib.load(f))
print(most["nev"])
for mikor in ("fok", "hetvege"):
    print(mikor, most[mikor]["nappal"], most[mikor]["ejjel"])
""",
    ),
    (
        "Fordítva rakja össze: az alapérték írja felül a tulajdonos beállítását, így a fájlnak nincs hatása.",
        """
import tomllib

ALAP = {"nev": "$nev", "fok": {"nappal": $nappal, "ejjel": $ejjel}, "hetvege": {"nappal": $hetvege, "ejjel": $ejjel}}


def beallitas(sajat):
    kesz = {}
    for kulcs, ertek in ALAP.items():
        if isinstance(ertek, dict):
            belso = dict(sajat.get(kulcs, {}))
            belso.update(ertek)
            kesz[kulcs] = belso
        else:
            kesz[kulcs] = sajat.get(kulcs, ertek)
    return kesz


with open("futes.toml", "rb") as f:
    most = beallitas(tomllib.load(f))
print(most["nev"])
for mikor in ("fok", "hetvege"):
    print(mikor, most[mikor]["nappal"], most[mikor]["ejjel"])
""",
    ),
]


def make(rng):
    nappal = rng.randint(20, 23)
    return {
        "nev": rng.choice(["nyaraló", "műhely", "iroda", "lakás"]),
        "nappal": nappal,
        "ejjel": nappal - rng.randint(2, 5),
        "hetvege": nappal + rng.randint(1, 3),
    }


def cases(rng, v):
    texts = [
        f"[fok]\nnappal = {rng.randint(14, 19)}\n",
        f"nev = 'pince'\n[hetvege]\nejjel = {rng.randint(5, 12)}\n",
        f"[fok]\nejjel = {rng.randint(5, 12)}\n[hetvege]\nnappal = {rng.randint(24, 28)}\n",
        "",
        "nev = 'garázs'\n[fok]\nnappal = 10\nejjel = 6\n[hetvege]\nnappal = 9\nejjel = 5\n",
    ]
    return [{"files": {"futes.toml": text}} for text in texts]
