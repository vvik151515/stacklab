TITLE = "Melyik csomag késik a legtöbbet?"
CHAPTER = "P6"
OBJECTIVES = "P6.o3 P6.o4 P6.o6"

TASK = """
Egy futárcég rendszere ilyen szöveget ad: `$pelda`. A csomagokat vessző választja el; minden csomagnál a kód és a késés percben áll, közöttük `=` jel. A nem késő csomagnál 0 szerepel.

Írj egy `kesok(szoveg)` függvényt, amely `(kód, perc)` tuple-ök listáját adja vissza: csak a késő csomagokat, a legnagyobb késéssel az elején. Egyforma késésnél a kód szerinti sorrend döntsön. Üres szövegre üres lista az eredmény.

A program végén írd ki a példa eredményét.
"""
SOLUTION = """
def kesok(szoveg):
    if not szoveg:
        return []
    csomagok = []
    for resz in szoveg.split(","):
        kod, perc = resz.split("=")
        if int(perc) > 0:
            csomagok.append((kod, int(perc)))
    return sorted(csomagok, key=lambda csomag: (-csomag[1], csomag[0]))


print(kesok("$pelda"))
"""
WHY = """
A két `split` a szöveg két szintjét bontja fel: előbb a csomagokat, aztán egy csomagon belül a kódot és a percet. A perc rögtön számmá válik; szövegként a `"95"` a `"120"` elé kerülne.

A kulcs egy tuple: a negatív perc miatt a nagy késés jön előre, egyezésnél pedig a kód dönt, növekvő sorrendben. A `reverse=True` mindkét szempontot megfordítaná.
"""
MISTAKES = [
    (
        "A percek szövegként vannak rendezve, ezért a `95` megelőzi a `120`-at.",
        """
def kesok(szoveg):
    if not szoveg:
        return []
    csomagok = []
    for resz in szoveg.split(","):
        kod, perc = resz.split("=")
        if int(perc) > 0:
            csomagok.append((kod, perc))
    csomagok.sort()
    csomagok.sort(key=lambda csomag: csomag[1], reverse=True)
    return [(kod, int(perc)) for kod, perc in csomagok]

print(kesok("$pelda"))
""",
    ),
    (
        "A pontosan érkező (0 perces) csomagok is a listában vannak.",
        """
def kesok(szoveg):
    if not szoveg:
        return []
    csomagok = []
    for resz in szoveg.split(","):
        kod, perc = resz.split("=")
        csomagok.append((kod, int(perc)))
    return sorted(csomagok, key=lambda csomag: (-csomag[1], csomag[0]))

print(kesok("$pelda"))
""",
    ),
    (
        "A `reverse=True` az egyforma késésű csomagok kód szerinti sorrendjét is megfordítja.",
        """
def kesok(szoveg):
    if not szoveg:
        return []
    csomagok = []
    for resz in szoveg.split(","):
        kod, perc = resz.split("=")
        if int(perc) > 0:
            csomagok.append((kod, int(perc)))
    return sorted(csomagok, key=lambda csomag: (csomag[1], csomag[0]), reverse=True)

print(kesok("$pelda"))
""",
    ),
    (
        "A lista a kód szerint rendezett, nem a késés szerint: a `sorted` kulcs nélkül a tuple első elemét nézi.",
        """
def kesok(szoveg):
    if not szoveg:
        return []
    csomagok = []
    for resz in szoveg.split(","):
        kod, perc = resz.split("=")
        if int(perc) > 0:
            csomagok.append((kod, int(perc)))
    return sorted(csomagok)

print(kesok("$pelda"))
""",
    ),
]


def text(rng, delays):
    codes = rng.sample(range(10, 99), len(delays))
    pairs = [f"CS{c}={d}" for c, d in zip(codes, delays)]
    return ",".join(rng.sample(pairs, len(pairs)))


def make(rng):
    return {"pelda": text(rng, [rng.randint(100, 180), rng.randint(20, 95), 0, rng.randint(5, 9)])}


def cases(rng, v):
    same = rng.randint(30, 90)
    texts = [
        v["pelda"],
        text(rng, [same, same, 0, rng.randint(100, 200)]),
        text(rng, [0, 0]),
        "",
        text(rng, [rng.randint(1, 9)]),
        f"CS11={rng.randint(5, 9)},CS12={rng.randint(110, 190)},CS13={same}",
    ]
    return [{"call": f"kesok('{t}')"} for t in texts]
