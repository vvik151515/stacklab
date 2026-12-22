TITLE = "Törött képek a weblapon"
CHAPTER = "D1"
OBJECTIVES = "D1.o1"

TASK = """
Egy egyesület weblapja mappákba rendezett oldalakból áll. Egy oldal így hivatkozik egy képre: `../kepek/logo.png`. Az ilyen hivatkozás **az oldal mappájából** indul, tehát az oldal fájlneve nem számít bele.

Írj egy `torott(oldal, hivatkozasok, fajlok)` függvényt. Az `oldal` az oldal helye (például `"honlap/hirek/tavasz.html"`), a `fajlok` a létező fájlok listája. A függvény azoknak a hivatkozásoknak a **teljes helyét** adja vissza, a megadott sorrendben, amelyekhez nincs fájl. A hivatkozásokban `.` és `..` is lehet.

A program végén írd ki az eredményt ehhez az oldalhoz: `"$oldal"`, ezekkel a hivatkozásokkal: `$hiv`, és ezekkel a fájlokkal: `$fajlok`.
"""
SOLUTION = """
def torott(oldal, hivatkozasok, fajlok):
    hianyzo = []
    for hivatkozas in hivatkozasok:
        hely = oldal.split("/")[:-1]
        for resz in hivatkozas.split("/"):
            if resz == "..":
                hely.pop()
            elif resz != ".":
                hely.append(resz)
        cel = "/".join(hely)
        if cel not in fajlok:
            hianyzo.append(cel)
    return hianyzo


print(torott("$oldal", $hiv, $fajlok))
"""
WHY = """
A weblap hivatkozása ugyanolyan relatív útvonal, mint amit a terminálban írsz, csak itt nem az aktuális mappa a kiindulópont, hanem **az oldal mappája**. Ezért kell az oldal útjának utolsó részét, a fájlnevet előbb levenni.

A `hely` listát minden hivatkozásnál újra kell készíteni. Ha egyszer készül el, a második hivatkozás már onnan indul, ahová az első eljutott.

A teljes hely azért hasznosabb válasz a beírt hivatkozásnál, mert megmutatja, hol kereste a böngésző a képet.
"""
MISTAKES = [
    (
        "A fájlnevet is mappának veszi, ezért minden hivatkozás eggyel mélyebbről indul.",
        """
def torott(oldal, hivatkozasok, fajlok):
    hianyzo = []
    for hivatkozas in hivatkozasok:
        hely = oldal.split("/")
        for resz in hivatkozas.split("/"):
            if resz == "..":
                hely.pop()
            elif resz != ".":
                hely.append(resz)
        cel = "/".join(hely)
        if cel not in fajlok:
            hianyzo.append(cel)
    return hianyzo

print(torott("$oldal", $hiv, $fajlok))
""",
    ),
    (
        "A kiinduló helyet csak egyszer számolja ki, így a második hivatkozás már az első céljától indul.",
        """
def torott(oldal, hivatkozasok, fajlok):
    hianyzo = []
    hely = oldal.split("/")[:-1]
    for hivatkozas in hivatkozasok:
        for resz in hivatkozas.split("/"):
            if resz == ".." and hely:
                hely.pop()
            elif resz not in (".", ".."):
                hely.append(resz)
        cel = "/".join(hely)
        if cel not in fajlok:
            hianyzo.append(cel)
    return hianyzo

print(torott("$oldal", $hiv, $fajlok))
""",
    ),
    (
        "A beírt hivatkozást adja vissza, és nem azt a helyet, ahol a böngésző kereste.",
        """
def torott(oldal, hivatkozasok, fajlok):
    hianyzo = []
    for hivatkozas in hivatkozasok:
        hely = oldal.split("/")[:-1]
        for resz in hivatkozas.split("/"):
            if resz == "..":
                hely.pop()
            elif resz != ".":
                hely.append(resz)
        if "/".join(hely) not in fajlok:
            hianyzo.append(hivatkozas)
    return hianyzo

print(torott("$oldal", $hiv, $fajlok))
""",
    ),
]


def make(rng):
    part, other = rng.sample(["hirek", "tagok", "verseny", "naptar", "edzes"], 2)
    page = rng.choice(["index", "tavasz", "osz", "lista"])
    logo, photo = rng.sample(["logo.png", "csapat.jpg", "palya.jpg", "kupa.png", "terkep.png"], 2)
    return {
        "oldal": f"honlap/{part}/{page}.html",
        "hiv": [f"../kepek/{logo}", f"./{photo}", f"../{other}/{photo}", "../stilus.css"],
        "fajlok": [f"honlap/kepek/{logo}", f"honlap/{other}/{photo}", "honlap/arculat/stilus.css"],
    }


def cases(rng, v):
    calls = [
        (v["oldal"], v["hiv"], v["fajlok"]),
        ("honlap/a/b/c.html", ["../../x.png", "../x.png", "x.png"], ["honlap/x.png", "honlap/a/b/x.png"]),
        ("honlap/index.html", ["./x.png", "a/../x.png", "a/x.png"], ["honlap/x.png"]),
        ("honlap/a/index.html", ["../b/y.png", "../b/z.png"], []),
        ("honlap/a/index.html", [], ["honlap/x.png"]),
    ]
    return [{"call": f"torott({a!r}, {b!r}, {c!r})"} for a, b, c in calls]
