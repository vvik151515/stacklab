TITLE = "Mekkora szám fér a rajtszámchipre?"
CHAPTER = "F2"
OBJECTIVES = "F2.o2"

TASK = """
Egy futóversenyen minden induló cipőjére chip kerül, benne egy sorszámmal. A sorszámozás nullával kezdődik. A chipre egész **bájtokat** lehet írni, és minden bájt lassítja a leolvasást, ezért a szervezők a lehető legkevesebbet szeretnék.

Írj egy `chip(indulok)` függvényt, amely két számot ad vissza: hány bájt kell ennyi induló megkülönböztetéséhez (legalább egy), és hány további induló férne még el ugyanennyi bájton.

A program végén írd ki az eredményt **$indulok** indulóra.
"""
SOLUTION = """
def chip(indulok):
    bajt = 1
    while 256**bajt < indulok:
        bajt += 1
    return bajt, 256**bajt - indulok


print(chip($indulok))
"""
WHY = """
Egy bájton 256 érték van, két bájton 256 · 256. Addig kell növelni a bájtok számát, amíg a lehetőségek száma eléri az indulókét.

A határ a kényes hely. A legnagyobb sorszám egy bájton 255, de mivel a számozás nullától indul, ez a **256.** induló. Pontosan 256 indulóhoz ezért egy bájt még elég, és nem marad szabad hely.
"""
MISTAKES = [
    (
        "A legnagyobb sorszámmal számoltál, nem a sorszámok darabszámával: egy bájton 256 különböző érték van, mert a nulla is egy.",
        """
def chip(indulok):
    bajt = 1
    while 256**bajt - 1 < indulok:
        bajt += 1
    return bajt, 256**bajt - 1 - indulok


print(chip($indulok))
""",
    ),
    (
        "Biteket számoltál, a chipre viszont csak egész bájtokat lehet írni.",
        """
def chip(indulok):
    bit = 1
    while 2**bit < indulok:
        bit += 1
    return bit, 2**bit - indulok


print(chip($indulok))
""",
    ),
    (
        "Minden bájttal csak 256-tal több helyet számoltál. A bájtok lehetőségei szorzódnak, nem összeadódnak.",
        """
def chip(indulok):
    bajt = 1
    while 256 * bajt < indulok:
        bajt += 1
    return bajt, 256 * bajt - indulok


print(chip($indulok))
""",
    ),
]


def make(rng):
    return {"indulok": rng.randint(600, 40000)}


def cases(rng, v):
    groups = [v["indulok"], 1, rng.randint(2, 200), 255, 256, 257, 65536, 65537, rng.randint(70000, 900000)]
    return [{"call": f"chip({n})"} for n in groups]
