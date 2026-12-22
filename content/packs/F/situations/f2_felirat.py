TITLE = "Fekete vagy fehér felirat?"
CHAPTER = "F2"
OBJECTIVES = "F2.o1"

TASK = """
Egy pólónyomda honlapján a vevő színkóddal választ alapszínt, például `#0B5A73`. A kód három bájt tizenhatos alakban: piros, zöld és kék erőssége, 0 és 255 között. A minta felirata sötét pólón fehér, világoson fekete.

Írj egy `felirat(kod)` függvényt. A szín világossága: (299 · piros + 587 · zöld + 114 · kék) / 1000. Ha ez **legalább 128**, az eredmény `"fekete"`, különben `"fehér"`. A betűk kicsik és nagyok is lehetnek. Ha a kód nem `#` jellel kezdődik, nem hat jegyű, vagy hibás jegy van benne, az eredmény `None`.

A program végén írd ki a feliratot ezekhez, soronként egyet: `$kodok`
"""
SOLUTION = """
def felirat(kod):
    jegyek = kod[1:].upper()
    if kod[:1] != "#" or len(jegyek) != 6:
        return None
    if not all(jegy in "0123456789ABCDEF" for jegy in jegyek):
        return None
    piros, zold, kek = [int(jegyek[i : i + 2], 16) for i in (0, 2, 4)]
    vilagossag = (299 * piros + 587 * zold + 114 * kek) / 1000
    return "fekete" if vilagossag >= 128 else "fehér"


for kod in $kodok:
    print(felirat(kod))
"""
WHY = """
Egy bájt pontosan két tizenhatos jegy, ezért a kódot kettesével kell feldarabolni, és minden darabot 16-os alappal olvasni. Az ellenőrzés az átváltás előtt áll, így hibás jegynél nem áll le a program.

A súlyok nem egyformák: a szem a zöldet látja a legvilágosabbnak, a kéket a legsötétebbnek. Ezért nem jó a három szám sima átlaga.
"""
MISTAKES = [
    (
        "Jegyenként olvas, nem bájtonként: csak az első három jegy számít.",
        """
def felirat(kod):
    jegyek = kod[1:].upper()
    if kod[:1] != "#" or len(jegyek) != 6:
        return None
    if not all(jegy in "0123456789ABCDEF" for jegy in jegyek):
        return None
    piros, zold, kek = [int(jegyek[i], 16) for i in (0, 1, 2)]
    return "fekete" if (299 * piros + 587 * zold + 114 * kek) / 1000 >= 128 else "fehér"

for kod in $kodok:
    print(felirat(kod))
""",
    ),
    (
        "Sima átlaggal számol, ezért a tiszta zöldet sötétnek veszi.",
        """
def felirat(kod):
    jegyek = kod[1:].upper()
    if kod[:1] != "#" or len(jegyek) != 6:
        return None
    if not all(jegy in "0123456789ABCDEF" for jegy in jegyek):
        return None
    szinek = [int(jegyek[i : i + 2], 16) for i in (0, 2, 4)]
    return "fekete" if sum(szinek) / 3 >= 128 else "fehér"

for kod in $kodok:
    print(felirat(kod))
""",
    ),
    (
        "A hibás kódot nem szűri, és leáll vagy hibás választ ad.",
        """
def felirat(kod):
    piros, zold, kek = [int(kod[i : i + 2], 16) for i in (1, 3, 5)]
    return "fekete" if (299 * piros + 587 * zold + 114 * kek) / 1000 >= 128 else "fehér"

for kod in $kodok:
    print(felirat(kod))
""",
    ),
]


def make(rng):
    return {"kodok": [f"#{rng.randint(0, 0xFFFFFF):06X}" for _ in range(3)]}


def cases(rng, v):
    codes = [*v["kodok"], "#00FF00", "#ffd700", "#0b5a73", "0B5A73", "#0B5A7", "#0B5A7G", "#808080", ""]
    return [{"call": f"felirat({c!r})"} for c in codes]
