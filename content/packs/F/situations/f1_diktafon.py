TITLE = "Miért telt meg a diktafon?"
CHAPTER = "F1"
OBJECTIVES = "F1.o5"

TASK = """
Egy diktafon memóriakártyája **$blokk bájtos** blokkokban oszt helyet: egy felvétel mindig egész számú blokkot foglal le, és a megkezdett blokk maradéka másnak már nem adható oda. A sok rövid felvétel ezért több helyet visz el, mint amennyit a méretük mutat.

Írj egy `foglalas(meretek, blokk)` függvényt. A `meretek` a felvételek mérete bájtban, listában. Az eredmény egy tuple két számmal: hány bájtot foglalnak le összesen, és ebből mennyi marad kihasználatlan. Az üres (0 bájtos) felvétel nem foglal blokkot.

A program végén írd ki az eredményt erre: `$meretek`, **$blokk** bájtos blokkokkal.
"""
SOLUTION = """
def foglalas(meretek, blokk):
    lefoglalt = 0
    for meret in meretek:
        blokkok = (meret + blokk - 1) // blokk
        lefoglalt += blokkok * blokk
    return lefoglalt, lefoglalt - sum(meretek)


print(foglalas($meretek, $blokk))
"""
WHY = """
A kerekítést felvételenként kell elvégezni, mert két felvétel nem osztozhat egy blokkon. Ha előbb összeadod a méreteket, és az összeget kerekíted fel, az olyan, mintha egyetlen nagy fájl volna.

A `(meret + blokk - 1) // blokk` felfelé kerekít. Ha a méret pontosan a blokk többszöröse, nem ad hozzá fölösleges blokkot, a 0 bájtos felvételnél pedig nulla az eredmény. A `math.ceil(meret / blokk)` ugyanezt adja.
"""
MISTAKES = [
    (
        "Az összeget kerekítetted fel, nem felvételenként a méretet. Két felvétel nem osztozhat egy blokkon.",
        """
def foglalas(meretek, blokk):
    osszes = sum(meretek)
    lefoglalt = (osszes + blokk - 1) // blokk * blokk
    return lefoglalt, lefoglalt - osszes

print(foglalas($meretek, $blokk))
""",
    ),
    (
        "Amikor a méret pontosan kitölt néhány blokkot (vagy nulla), a programod eggyel többet foglal a kelleténél.",
        """
def foglalas(meretek, blokk):
    lefoglalt = 0
    for meret in meretek:
        lefoglalt += (meret // blokk + 1) * blokk
    return lefoglalt, lefoglalt - sum(meretek)

print(foglalas($meretek, $blokk))
""",
    ),
    (
        "A megkezdett blokk kimaradt: a lefoglalt hely nem lehet kevesebb, mint a felvétel mérete.",
        """
def foglalas(meretek, blokk):
    lefoglalt = 0
    for meret in meretek:
        lefoglalt += meret // blokk * blokk
    return lefoglalt, lefoglalt - sum(meretek)

print(foglalas($meretek, $blokk))
""",
    ),
]


def make(rng):
    block = rng.choice([4096, 8192, 16384])
    return {"meretek": [rng.randint(300, block - 1), block + rng.randint(1, 900), rng.randint(200, 2000)], "blokk": block}


def cases(rng, v):
    n = rng.randint(2, 5)
    groups = [(v["meretek"], v["blokk"]), ([4096 * n], 4096), ([0, 1, 4097], 4096), ([], 4096), ([100] * (n * 10), 8192)]
    return [{"call": f"foglalas({m}, {b})"} for m, b in groups]
