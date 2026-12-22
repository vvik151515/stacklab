TITLE = "Megbízható-e a szenzor?"
CHAPTER = "P6"
OBJECTIVES = "P6.o2 P6.o5"
KIND = "debug"

TASK = """
Egy géptermi hőmérő néha kiugró értéket küld, ezért a program a mérések közül elhagyja a legkisebbet és a legnagyobbat, és a többi átlagát adja vissza egy tizedesre kerekítve. Háromnál kevesebb mérésnél `None` az eredmény.

A kapott program a mai mérésekre ($meresek) jó átlagot számol, mégis hibás: a mérések száma a hívás után megváltozik, és két mérésnél leáll. Javítsd ki. A függvény neve és paramétere maradjon, a kapott lista nem változhat meg.
"""
STARTER = """
import statistics


def atlag(meresek):
    meresek.remove(min(meresek))
    meresek.remove(max(meresek))
    return round(statistics.mean(meresek), 1)


mai = $meresek
print(atlag(mai))
print("Mérések száma:", len(mai))
"""
SOLUTION = """
import statistics


def atlag(meresek):
    if len(meresek) < 3:
        return None
    kozepso = sorted(meresek)[1:-1]
    return round(statistics.mean(kozepso), 1)


mai = $meresek
print(atlag(mai))
print("Mérések száma:", len(mai))
"""
WHY = """
A paraméter a hívó listájára mutat, ezért a `remove` onnan törölt. A `sorted` új listát ad, ennek az `[1:-1]` szelete pontosan a legkisebb és a legnagyobb nélküli rész, és a hívó adatai érintetlenek maradnak.

Két mérésnél a törlés után üres lista maradna, az átlaga `StatisticsError`. Az ilyen szélső esetet a számítás előtt kell kiszűrni.
"""
MISTAKES = [
    (
        "A függvény még mindig a hívó listájából töröl.",
        """
import statistics

def atlag(meresek):
    if len(meresek) < 3:
        return None
    meresek.remove(min(meresek))
    meresek.remove(max(meresek))
    return round(statistics.mean(meresek), 1)

mai = $meresek
print(atlag(mai))
print("Mérések száma:", len(mai))
""",
    ),
    (
        "A szélső értékek összes előfordulása kimarad, nem csak egy-egy.",
        """
import statistics

def atlag(meresek):
    if len(meresek) < 3:
        return None
    kozepso = [x for x in meresek if min(meresek) < x < max(meresek)]
    if not kozepso:
        return None
    return round(statistics.mean(kozepso), 1)

mai = $meresek
print(atlag(mai))
print("Mérések száma:", len(mai))
""",
    ),
    (
        "A szelet a mérések sorrendje szerint vág: az első és az utolsó mérés marad ki, nem a legkisebb és a legnagyobb.",
        """
import statistics

def atlag(meresek):
    if len(meresek) < 3:
        return None
    return round(statistics.mean(meresek[1:-1]), 1)

mai = $meresek
print(atlag(mai))
print("Mérések száma:", len(mai))
""",
    ),
]


def make(rng):
    normal = [rng.randint(20, 24) for _ in range(4)]
    data = [normal[0], 85, *normal[1:3], -40, normal[3]]
    return {"meresek": data}


def cases(rng, v):
    low = rng.randint(17, 20)
    lists = [
        v["meresek"],
        [low, low, low + 4, low + 7, low + 7],
        [low + 3, 90, low],
        [low, low + 2],
        [],
        [low + 5, low, 70, low + 1, low + 9],
    ]
    return [{"call": f"(lambda m: (atlag(m), len(m)))({x})"} for x in lists]
