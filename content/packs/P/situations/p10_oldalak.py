TITLE = "Túl vékony könyvek"
CHAPTER = "P10"
OBJECTIVES = "P10.o1 P9.o2"
KIND = "debug"

TASK = """
Egy könyvtár programja az összes oldalszámot számolja ki a `konyvek.csv` fájlból (`cim,szerzo,oldal` fejléccel). A program lefut, de az eredmény rossz: `$rossz`, pedig a könyvtárosok szerint `$jo` körül kellene lennie. Azt is írja, hogy sok a hibás sor, de a fájlt táblázatkezelőben megnyitva minden sor rendben van.

Keresd meg az okot, és javítsd ki a programot. Az a sor valóban hibás, amelyikben az oldalszám nem egész szám, vagy nincs is ott.
"""
STARTER = """
osszes = 0
hibas = 0
with open("konyvek.csv", encoding="utf-8") as f:
    for sor in f.read().splitlines()[1:]:
        try:
            osszes += int(sor.split(",")[2])
        except (ValueError, IndexError):
            hibas += 1
print(osszes, "oldal,", hibas, "hibás sor")
"""
SOLUTION = """
import csv

osszes = 0
hibas = 0
with open("konyvek.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        try:
            osszes += int(sor["oldal"] or "")
        except ValueError:
            hibas += 1
print(osszes, "oldal,", hibas, "hibás sor")
"""
WHY = """
A program nem áll meg, mert a hibát elkapja és megszámolja. A nyom az, hogy a „hibás” sorok a táblázatban jók. Írasd ki az egyiket az `except` ágban: a címében vessző van, ezért a `split(",")` négy részre vágja, és a harmadik helyen a szerző áll az oldalszám helyett.

A javítás nem egy ügyesebb darabolás, hanem a `csv` modul: az tudja, hogy az idézőjelek közötti vessző az értékhez tartozik. A rövid sornál a `DictReader` `None` értéket ad az oldalszám helyére, erre is gondolni kell.
"""
MISTAKES = [
    (
        "Az utolsó részt veszi oldalszámnak. A vesszős címeknél ez jó, de ha a sorból hiányzik az oldalszám, és a szerző helyén szám áll, azt is hozzáadja; az idézőjelbe tett számot pedig hibásnak látja.",
        """
osszes = 0
hibas = 0
with open("konyvek.csv", encoding="utf-8") as f:
    for sor in f.read().splitlines()[1:]:
        try:
            osszes += int(sor.split(",")[-1])
        except ValueError:
            hibas += 1
print(osszes, "oldal,", hibas, "hibás sor")
""",
    ),
    (
        "A hiányzó oldalszám `None`, és az `int(None)` nem `ValueError`, hanem `TypeError` hibát ad. A program az első rövid sornál megáll.",
        """
import csv

osszes = 0
hibas = 0
with open("konyvek.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        try:
            osszes += int(sor["oldal"])
        except ValueError:
            hibas += 1
print(osszes, "oldal,", hibas, "hibás sor")
""",
    ),
    (
        "A rossz sorokat nem számolja, csak átlépi. Így senki nem tudja meg, hogy javítani kellene őket.",
        """
import csv

osszes = 0
hibas = 0
with open("konyvek.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        try:
            osszes += int(sor["oldal"] or "")
        except ValueError:
            pass
print(osszes, "oldal,", hibas, "hibás sor")
""",
    ),
]


ROWS = [
    ('"Ég, föld, tenger"', "Kiss Anna"),
    ("Tüskevár", "Fekete István"),
    ('"Jó reggelt, világ"', "Nagy Béla"),
    ("Abigél", "Szabó Magda"),
]


def _file(pages):
    return "cim,szerzo,oldal\n" + "".join(f"{cim},{ki},{oldal}\n" for (cim, ki), oldal in zip(ROWS, pages))


def make(rng):
    pages = [rng.randint(90, 480) for _ in ROWS]
    return {
        "p0": pages[0],
        "p1": pages[1],
        "p2": pages[2],
        "p3": pages[3],
        "jo": sum(pages),
        "rossz": f"{pages[1] + pages[3]} oldal, 2 hibás sor",
    }


def cases(rng, v):
    first = _file([v["p0"], v["p1"], v["p2"], v["p3"]])
    second = _file([rng.randint(50, 500), "sok", rng.randint(50, 500), ""])
    third = _file([rng.randint(50, 500)]) + 'Rövid,1984\n"Vessző, a végén",Kis Pál,"77"\n'
    return [{"files": {"konyvek.csv": text}} for text in (first, second, third, "cim,szerzo,oldal\n")]
