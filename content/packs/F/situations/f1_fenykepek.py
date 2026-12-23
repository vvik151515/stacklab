TITLE = "Belefér a mobilkeretbe?"
CHAPTER = "F1"
OBJECTIVES = "F1.o3"

TASK = """
Nyaralás után a telefonod a képeket mobilneten tölti fel a családi tárhelyre. A telefon a képek méretét **MiB**-ban mutatja, a szolgáltató a kapcsolat sebességét **Mbit/s**-ban, a havi adatkeretet **GB**-ban adja meg.

Írj egy `feltoltes(meretek, mbit, keret_gb)` függvényt. A `meretek` a képek mérete MiB-ban, listában. Az eredmény egy tuple két elemmel: hány **perc** alatt mennek fel a képek (egész szám, felfelé kerekítve), és belefér-e az egész a keretbe (`True` vagy `False`; ha pontosan annyi, belefér).

A program végén írd ki az eredményt ezekre a képekre: $meretek, **$mbit Mbit/s** sebességnél és **$keret GB** kerettel.
"""
SOLUTION = """
import math


def feltoltes(meretek, mbit, keret_gb):
    bajt = sum(meretek) * 1024**2
    perc = math.ceil(bajt * 8 / (mbit * 1000**2) / 60)
    return perc, bajt <= keret_gb * 1000**3


print(feltoltes($meretek, $mbit, $keret))
"""
WHY = """
Három mértékegység találkozik, ezért minden átváltás a bájton keresztül megy. A képek MiB-ja 1024-es váltás, a keret GB-ja ezres, a sebesség pedig bitben van, tehát a bájtot szorozni kell nyolccal.

A kerekítés a legvégére marad. Ha képenként vagy előbb másodpercre kerekítenél, az apró eltérések összeadódnának.
"""
MISTAKES = [
    (
        "A pontosan betelt keretet túllépésnek veszi: a „belefér” jele `<=`.",
        """
import math

def feltoltes(meretek, mbit, keret_gb):
    bajt = sum(meretek) * 1024**2
    return math.ceil(bajt * 8 / (mbit * 1000**2) / 60), bajt < keret_gb * 1000**3

print(feltoltes($meretek, $mbit, $keret))
""",
    ),
    (
        "Kimarad a bájt és a bit közti nyolcas szorzó, ezért az idő nyolcad annyi.",
        """
import math

def feltoltes(meretek, mbit, keret_gb):
    bajt = sum(meretek) * 1024**2
    return math.ceil(bajt / (mbit * 1000**2) / 60), bajt <= keret_gb * 1000**3

print(feltoltes($meretek, $mbit, $keret))
""",
    ),
    (
        "A MiB is ezres váltással számol: a keret határán rossz a döntés.",
        """
import math

def feltoltes(meretek, mbit, keret_gb):
    bajt = sum(meretek) * 1000**2
    return math.ceil(bajt * 8 / (mbit * 1000**2) / 60), bajt <= keret_gb * 1000**3

print(feltoltes($meretek, $mbit, $keret))
""",
    ),
    (
        "Az idő lefelé kerekítődik: a megkezdett perc hiányzik.",
        """
def feltoltes(meretek, mbit, keret_gb):
    bajt = sum(meretek) * 1024**2
    return int(bajt * 8 / (mbit * 1000**2) / 60), bajt <= keret_gb * 1000**3

print(feltoltes($meretek, $mbit, $keret))
""",
    ),
]


def make(rng):
    sizes = [rng.randint(3, 12) * 100 for _ in range(rng.randint(3, 5))]
    return {"meretek": sizes, "mbit": rng.choice([5, 10, 20]), "keret": rng.randint(2, 4)}


def cases(rng, v):
    calls = [
        f"feltoltes({v['meretek']}, {v['mbit']}, {v['keret']})",
        "feltoltes([980], 10, 1)",
        "feltoltes([500, 450], 10, 1)",
        "feltoltes([], 20, 1)",
        "feltoltes([1953125], 1000, 2048)",  # exactly 2048 GB
        f"feltoltes([{rng.randint(20, 60)}, {rng.randint(20, 60)}], 5, 1)",
    ]
    return [{"call": c} for c in calls]
