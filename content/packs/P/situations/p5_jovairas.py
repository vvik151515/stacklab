TITLE = "Hibás jóváírás a szolgáltatási szerződésben"
CHAPTER = "P5"
OBJECTIVES = "P5.o1 P5.o2"
KIND = "debug"

TASK = """
Egy tárhelyszolgáltató jóváírást ad, ha a havi rendelkezésre állás elmarad a vállalttól:

- legalább **$vallalt%**: nincs jóváírás (0%);
- $vallalt% alatt, de legalább $also%: a havi díj **$kicsi%-a**;
- $also% alatt: a havi díj **$nagy%-a**.

A `jovairas(elerheto)` függvénynek a jóváírás százalékát kell visszaadnia, a `visszajar(elerheto, dij)` függvénynek az összeget. A kapott program lefut, de két hiba van benne: a súlyos kiesésre is a kisebb jóváírást adja, és az összeg minden ügyfélnél ugyanaz. Javítsd ki. A függvények neve és paraméterei maradjanak.
"""
STARTER = """
dij = $dij


def jovairas(elerheto):
    if elerheto >= $vallalt:
        return 0
    if elerheto < $vallalt:
        return $kicsi
    if elerheto < $also:
        return $nagy


def visszajar(elerheto, havi_dij):
    return dij * jovairas(elerheto) / 100


print(visszajar($pelda, dij))
"""
SOLUTION = """
dij = $dij


def jovairas(elerheto):
    if elerheto >= $vallalt:
        return 0
    if elerheto >= $also:
        return $kicsi
    return $nagy


def visszajar(elerheto, havi_dij):
    return havi_dij * jovairas(elerheto) / 100


print(visszajar($pelda, dij))
"""
WHY = """
Az első `return` befejezi a függvényt. Az eredeti programban minden vállalás alatti érték megfelelt a második feltételnek, ezért a harmadikhoz soha nem jutott el a végrehajtás. A sávokat egy irányból kell végigvenni: ha a legjobb már kilépett, a következő feltételnek csak az alsó határt kell néznie, és a végén maradó `return` a legrosszabb eset.

A másik hiba a hatókörből jön: a `visszajar` a `havi_dij` paraméter helyett a globális `dij` változót olvasta. Az első ügyfélnél ez éppen jó számot adott, a másodiknál már nem.
"""
MISTAKES = [
    (
        "A sávok sorrendje még rossz: az első `return` befejezi a függvényt, így a nagyobb jóváírásig nem jut el.",
        """
dij = $dij

def jovairas(elerheto):
    if elerheto >= $vallalt:
        return 0
    if elerheto < $vallalt:
        return $kicsi
    if elerheto < $also:
        return $nagy

def visszajar(elerheto, havi_dij):
    return havi_dij * jovairas(elerheto) / 100

print(visszajar($pelda, dij))
""",
    ),
    (
        "A `visszajar` még mindig a globális `dij` változóval számol, nem a kapott paraméterrel.",
        """
dij = $dij

def jovairas(elerheto):
    if elerheto >= $vallalt:
        return 0
    if elerheto >= $also:
        return $kicsi
    return $nagy

def visszajar(elerheto, havi_dij):
    return dij * jovairas(elerheto) / 100

print(visszajar($pelda, dij))
""",
    ),
    (
        "A határérték rossz oldalra került: a pontosan teljesített vállalásért nem jár jóváírás, és az alsó határ még a kisebb sávba tartozik.",
        """
dij = $dij

def jovairas(elerheto):
    if elerheto > $vallalt:
        return 0
    if elerheto > $also:
        return $kicsi
    return $nagy

def visszajar(elerheto, havi_dij):
    return havi_dij * jovairas(elerheto) / 100

print(visszajar($pelda, dij))
""",
    ),
]


def make(rng):
    promised, low = rng.choice([(99.9, 99), (99.5, 98), (99.9, 99.5), (99, 95)])
    small, big = rng.choice([(10, 25), (5, 20), (10, 30)])
    return {
        "vallalt": promised,
        "also": low,
        "kicsi": small,
        "nagy": big,
        "dij": rng.choice([20000, 45000, 80000]),
        "pelda": low - rng.choice([1, 2, 3]),
    }


def cases(rng, v):
    fee = rng.choice([12000, 30000, 64000])
    middle = round((v["vallalt"] + v["also"]) / 2, 2)
    return [
        {"call": f"visszajar({v['pelda']}, {fee})"},
        {"call": f"jovairas({v['pelda']})"},
        {"call": f"jovairas({middle})"},
        {"call": f"jovairas({v['vallalt']})"},
        {"call": f"jovairas({v['also']})"},
        {"call": "jovairas(100)"},
        {"call": f"visszajar({middle}, {fee + 1000})"},
    ]
