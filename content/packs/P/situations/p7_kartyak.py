TITLE = "Melyik kártyát érdemes elcserélni?"
CHAPTER = "P7"
OBJECTIVES = "P7.o5 P7.o6"

TASK = """
Két barát focis kártyákat gyűjt. Mindegyikük felírta a kártyái számát egy listába; amelyikből több van, az többször szerepel. Cserélni akkor érdemes egy kártyát, ha az egyiküknek **legalább kettő** van belőle, a másiknak **egy sincs**.

Írj egy `csere(enyem, tied)` függvényt, amely két listából álló tuple-t ad vissza: elöl azok a kártyák, amelyeket én adhatok, utána azok, amelyeket te adhatsz. Mindkét lista növekvő sorrendű, és egy kártya csak egyszer szerepel benne. Ha nincs mit cserélni, a lista üres.

A program végén írd ki az eredményt ezekre: `$enyem`, `$tied`.
"""
SOLUTION = """
import collections


def adhato(ado, kapo):
    darab = collections.Counter(ado)
    felesleg = {kartya for kartya, db in darab.items() if db >= 2}
    return sorted(felesleg.difference(kapo))


def csere(enyem, tied):
    return adhato(enyem, tied), adhato(tied, enyem)


print(csere($enyem, $tied))
"""
WHY = """
Két külön kérdés van benne, és mindkettőhöz más szerkezet illik. Hány van belőle? Ez számlálás, szótárral vagy `Counter`-rel. Mi hiányzik a másiknál? Ez halmazkülönbség. Halmazzal önmagában nem megy, mert az elfelejti a darabszámot.

A két irány ugyanaz a művelet, felcserélt szerepekkel, ezért érdemes egy függvénybe tenni.
"""
MISTAKES = [
    (
        "Az a kártya is a listában van, amelyikből csak egy van: a halmaz elfelejti a darabszámot.",
        """
def csere(enyem, tied):
    return sorted(set(enyem).difference(tied)), sorted(set(tied).difference(enyem))


print(csere($enyem, $tied))
""",
    ),
    (
        "Olyan kártyát is felajánl, amelyik a másiknak már megvan.",
        """
def dupla(kartyak):
    return sorted({k for k in kartyak if kartyak.count(k) >= 2})


def csere(enyem, tied):
    return dupla(enyem), dupla(tied)


print(csere($enyem, $tied))
""",
    ),
    (
        "Ugyanaz a kártya többször szerepel, annyiszor, ahány példány van belőle.",
        """
def adhato(ado, kapo):
    return sorted([k for k in ado if ado.count(k) >= 2 and k not in kapo])


def csere(enyem, tied):
    return adhato(enyem, tied), adhato(tied, enyem)


print(csere($enyem, $tied))
""",
    ),
    (
        "A két irány fel van cserélve: elöl az áll, amit a másik adhat.",
        """
def adhato(ado, kapo):
    return sorted({k for k in ado if ado.count(k) >= 2 and k not in kapo})


def csere(enyem, tied):
    return adhato(tied, enyem), adhato(enyem, tied)


print(csere($enyem, $tied))
""",
    ),
]


def cards(rng, count):
    """Each side has a spare the other lacks, a spare the other has too, and a single card."""
    numbers = rng.sample(range(1, 99), count)
    mine = [numbers[0], numbers[0], numbers[1], numbers[1], numbers[2], *numbers[5:]]
    yours = [numbers[3], numbers[3], numbers[3], numbers[1], numbers[4]]
    rng.shuffle(mine)
    rng.shuffle(yours)
    return mine, yours


def make(rng):
    mine, yours = cards(rng, 6)
    return {"enyem": mine, "tied": yours}


def cases(rng, v):
    spare = rng.sample(range(1, 99), 3)
    pairs = [
        (v["enyem"], v["tied"]),
        cards(rng, 7),
        cards(rng, 8),
        (spare * 2, []),
        ([], spare * 2),
        (spare, spare),
        ([], []),
    ]
    return [{"call": f"csere({mine}, {yours})"} for mine, yours in pairs]
