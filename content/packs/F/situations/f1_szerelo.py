TITLE = "Hányszor megy le a szerelő a kocsihoz?"
CHAPTER = "F1"
OBJECTIVES = "F1.o2"

TASK = """
Egy szerelő a harmadik emeleten dolgozik, a szerszámai a kocsiban vannak. Egy út le és vissza **$ut perc**. Amit egyszer felhozott, az fent marad.

Kétféleképpen dolgozhat. **Egyenként:** amikor egy szerszám először kell, lemegy érte. **Előre:** a munka előtt összeírja, mi kell majd, és egy úton egyszerre legfeljebb **$kez** szerszámot hoz fel.

Írj egy `utak(kellenek, ut, kez)` függvényt. A `kellenek` a szerszámok nevei a munka sorrendjében; ugyanaz többször is szerepelhet. Az eredmény egy tuple két számmal: hány perc megy el az utakra az első, és hány a második módszerrel. A kapott lista nem változhat meg.

A program végén írd ki az eredményt erre: `$kellenek`.
"""
SOLUTION = """
import math


def utak(kellenek, ut, kez):
    kulonbozo = len(set(kellenek))
    return kulonbozo * ut, math.ceil(kulonbozo / kez) * ut


print(utak($kellenek, $ut, $kez))
"""
WHY = """
Amit felhozott, az közel van, ezért minden szerszámért legfeljebb egyszer kell menni: a különböző szerszámok száma számít, nem az, hányszor kellenek.

A második módszernél ugyanennyi szerszám jön fel, csak kevesebb úttal, és a megkezdett út is teljes út. Ugyanez a különbség van aközött, hogy egy program ezerszer kér egy-egy adatot a hálózaton, vagy egyszer kéri el mind az ezret: az adat ugyanannyi, a várakozás nem.
"""
MISTAKES = [
    (
        "Minden használatnál újra lement érte, pedig ami egyszer felkerült, az fent marad.",
        """
import math


def utak(kellenek, ut, kez):
    return len(kellenek) * ut, math.ceil(len(set(kellenek)) / kez) * ut


print(utak($kellenek, $ut, $kez))
""",
    ),
    (
        "Az utolsó, félig telt út kimaradt: lefelé kerekítettél.",
        """
def utak(kellenek, ut, kez):
    kulonbozo = len(set(kellenek))
    return kulonbozo * ut, kulonbozo // kez * ut


print(utak($kellenek, $ut, $kez))
""",
    ),
    (
        "Mindig eggyel több utat számoltál, akkor is, ha a szerszámok pontosan kiadnak egész fordulókat.",
        """
def utak(kellenek, ut, kez):
    kulonbozo = len(set(kellenek))
    return kulonbozo * ut, (kulonbozo // kez + 1) * ut


print(utak($kellenek, $ut, $kez))
""",
    ),
]


def make(rng):
    tools = ["fúró", "kulcs", "fogó", "mérőszalag", "kalapács", "csavarhúzó", "vízmérték"]
    chosen = rng.sample(tools, 5)
    needed = [*chosen, *rng.sample(chosen, 3)]
    rng.shuffle(needed)
    return {"kellenek": needed, "ut": rng.randint(3, 9), "kez": rng.choice([2, 3, 4])}


def cases(rng, v):
    n = rng.randint(2, 6)
    groups = [
        (v["kellenek"], v["ut"], v["kez"]),
        (["fúró", "fogó", "kulcs", "fúró", "létra"], n, 2),
        (["fúró", "fúró", "fúró"], n + 1, 3),
        (["a", "b", "c", "d", "e", "f"], n + 2, 3),
        ([], n, 2),
    ]
    return [{"call": f"(lambda k: (utak(k, {ut}, {kez}), k))({needed})"} for needed, ut, kez in groups]
