TITLE = "Három nap múlva már nincs meg a felvétel"
CHAPTER = "F1"
OBJECTIVES = "F1.o3"
KIND = "debug"

TASK = """
Egy bolt biztonsági kamerái folyamatosan rögzítenek egy merevlemezre. Ha betelik, a legrégebbi felvétel törlődik. A kalkulátor szerint `$kamerak` kamera, kameránként **$mbit Mbit/s** és egy **$tb TB**-os lemez mellett hónapokig megmarad minden, a valóságban azonban csak néhány nap.

A `napok(kamerak, mbit, tb)` függvénynek azt kell visszaadnia, hány **teljes** nap felvétele fér el (egész szám, lefelé kerekítve). A lemezt a gyártó ezres váltással adja meg. Két hiba van benne, mindkettő egységhiba.
"""
STARTER = """
def napok(kamerak, mbit, tb):
    hely = tb * 1024**4
    masodpercenkent = kamerak * mbit * 1000**2
    return int(hely / masodpercenkent // 86400)


print(napok($kamerak, $mbit, $tb))
"""
SOLUTION = """
def napok(kamerak, mbit, tb):
    hely = tb * 1000**4
    masodpercenkent = kamerak * mbit * 1000**2 / 8
    return int(hely / masodpercenkent // 86400)


print(napok($kamerak, $mbit, $tb))
"""
WHY = """
Írd a sorok mellé az egységeket. A `hely` bájt, a `masodpercenkent` pedig **bit** per másodperc: a hányadosuk nem másodperc. Vagy a helyet kell bitre váltani, vagy a sebességet bájtra.

A nyolcas szorzó okozta a feltűnő hibát, ezt a valóság is megmutatta. A másik csendes: a TB ezres váltás, a program 1024-gyel számolt, és tíz százalékkal több helyet látott. Ez csak akkor derül ki, ha valaki éppen a tizedik napon keresi a felvételt.
"""
MISTAKES = [
    (
        "A nyolcas osztó megvan, de a lemez mérete még mindig 1024-es váltással szerepel, pedig a gyártó TB-ja ezres.",
        """
def napok(kamerak, mbit, tb):
    hely = tb * 1024**4
    masodpercenkent = kamerak * mbit * 1000**2 / 8
    return int(hely / masodpercenkent // 86400)


print(napok($kamerak, $mbit, $tb))
""",
    ),
    (
        "A váltás ezres lett, de a sebesség még mindig bit, a hely pedig bájt.",
        """
def napok(kamerak, mbit, tb):
    hely = tb * 1000**4
    masodpercenkent = kamerak * mbit * 1000**2
    return int(hely / masodpercenkent // 86400)


print(napok($kamerak, $mbit, $tb))
""",
    ),
    (
        "A nyolccal rossz irányba váltottál: a bájtból kevesebb van, mint a bitből.",
        """
def napok(kamerak, mbit, tb):
    hely = tb * 1000**4
    masodpercenkent = kamerak * mbit * 1000**2 * 8
    return int(hely / masodpercenkent // 86400)


print(napok($kamerak, $mbit, $tb))
""",
    ),
]


def make(rng):
    return {"kamerak": rng.randint(4, 9), "mbit": rng.choice([4, 5, 6, 8]), "tb": rng.choice([4, 6, 8, 10])}


def cases(rng, v):
    groups = [
        (v["kamerak"], v["mbit"], v["tb"]),
        (1, 1, 1),
        (2, rng.choice([3, 7]), 12),
        (16, 8, 1),
        (1, 8, 20),
    ]
    return [{"call": f"napok({a}, {b}, {c})"} for a, b, c in groups]
