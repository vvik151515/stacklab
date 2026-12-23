TITLE = "Működik majd nála is?"
CHAPTER = "D1"
OBJECTIVES = "D1.o3"

TASK = """
Egy barátod játékot írt, és a mappáját elküldi neked. A játék képeket és hangokat tölt be. Amelyik hivatkozás kimutat a játék mappájából, az nálad törött lesz, hiszen csak ezt az egy mappát kapod meg.

Írj egy `torott(hivatkozasok)` függvényt, amely az eredeti sorrendben visszaadja azokat a hivatkozásokat, amelyek nem maradnak a mappán belül. Az útvonalakat `/` tagolja, és a játék mappájából indulnak. Kétféle baj van:

- a hivatkozás `/` jellel kezdődik: ez a barátod gépének gyökerétől induló teljes útvonal;
- valamelyik lépésnél a `..` a játék mappája fölé visz, akkor is, ha utána visszatérne.

A `kepek/../hang/zene.mp3` jó: a `..` csak a `kepek` mappából lép ki.

A program végén írd ki az eredményt erre: `$hivatkozasok`
"""
SOLUTION = """
def kilog(ut):
    if ut.startswith("/"):
        return True
    melyseg = 0
    for resz in ut.split("/"):
        if resz == "..":
            melyseg -= 1
        elif resz != ".":
            melyseg += 1
        if melyseg < 0:
            return True
    return False


def torott(hivatkozasok):
    return [ut for ut in hivatkozasok if kilog(ut)]


print(torott($hivatkozasok))
"""
WHY = """
A projektmappa próbája az, hogy máshová másolva is működik-e. Ehhez minden hivatkozásnak a mappán belül kell maradnia.

Nem elég azt nézni, van-e az útban `..`: a `kepek/../hang/zene.mp3` végig bent marad. Ezért számoljuk a mélységet: befelé egy, kifelé mínusz egy, és ha **bármikor** nulla alá megy, az út kilógott.

A `../jatek/hos.png` azért alattomos, mert a barátodnál működik: kilép, majd vissza a `jatek` nevű mappába. Nálad viszont a mappának más neve is lehet.
"""
MISTAKES = [
    (
        "Minden utat töröttnek vesz, amelyben van két pont.",
        """
def torott(hivatkozasok):
    return [ut for ut in hivatkozasok if ut.startswith("/") or ".." in ut]

print(torott($hivatkozasok))
""",
    ),
    (
        "Csak a végén nézi a mélységet, ezért nem veszi észre, ha az út közben kilép és visszatér.",
        """
def torott(hivatkozasok):
    rosszak = []
    for ut in hivatkozasok:
        reszek = [r for r in ut.split("/") if r != "."]
        fel = reszek.count("..")
        if ut.startswith("/") or fel > len(reszek) - fel:
            rosszak.append(ut)
    return rosszak

print(torott($hivatkozasok))
""",
    ),
]

NEVEK = ["hos", "varazslo", "sarkany", "hajo", "kulcs", "labirintus"]


def make(rng):
    a, b, c, d = rng.sample(NEVEK, 4)
    utak = [f"kepek/{a}.png", f"../kozos/{b}.png", f"kepek/../hang/{c}.mp3", f"/letoltes/{d}.png", f"../jatek/{a}.mp3"]
    rng.shuffle(utak)
    return {"hivatkozasok": utak}


def cases(rng, v):
    groups = [
        v["hivatkozasok"],
        [],
        ["hos.png", "./hos.png", "kepek/./hos.png"],
        ["a/b/../../c.png", "a/b/../../../c.png"],
        ["../a/b/c.png"],
        ["/a.png", "a/../../a/b/a.png"],
    ]
    return [{"call": f"torott({paths!r})"} for paths in groups]
