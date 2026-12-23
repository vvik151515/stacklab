TITLE = "A pálya mérete"
CHAPTER = "P10"
OBJECTIVES = "P10.o2"
KIND = "read"

TASK = """
Egy játék mentése JSON-ba kerül, aztán vissza. Olvasd végig a programot, és írd le pontosan, mit ír ki. Minden sornál döntsd el: ugyanaz az érték jött vissza, vagy másik lett belőle?
"""
SOLUTION = """
import json

palya = {"nev": "$nev", "meret": ($a, $b), "kesz": False, "rekord": None, $szint: "$cim"}
vissza = json.loads(json.dumps(palya))
print(vissza["meret"])
print(vissza["kesz"], vissza["rekord"])
print($szint in vissza, "$szint" in vissza)
print(vissza == palya)
"""
WHY = """
A JSON-ban csak szótár, lista, szöveg, szám, igaz-hamis és `null` van.

- Tuple nincs köztük, ezért a `($a, $b)` párból lista lesz: `[$a, $b]`.
- A `False` és a `None` leírható (`false`, `null`), és ugyanaz jön vissza.
- Kulcs csak szöveg lehet. A `$szint` szám volt, `"$szint"` szöveg lett belőle.

Két helyen is más lett az adat, ezért az utolsó sor `False`. Mentés előtt ezt az egy sort érdemes minden új adatszerkezeten kipróbálni.
"""
MISTAKES = [
    (
        "A pár gömbölyű zárójellel maradt. A JSON-ban nincs tuple, lista jön vissza.",
        """
import json

palya = {"nev": "$nev", "meret": ($a, $b), "kesz": False, "rekord": None, $szint: "$cim"}
vissza = json.loads(json.dumps(palya))
vissza["meret"] = tuple(vissza["meret"])
print(vissza["meret"])
print(vissza["kesz"], vissza["rekord"])
print($szint in vissza, "$szint" in vissza)
print(vissza == palya)
""",
    ),
    (
        "A szám kulcsot számként kerested, és meg is találtad volna. A JSON-ban minden kulcs szöveg.",
        """
import json

palya = {"nev": "$nev", "meret": ($a, $b), "kesz": False, "rekord": None, $szint: "$cim"}
vissza = json.loads(json.dumps(palya))
vissza[$szint] = vissza.pop("$szint")
print(vissza["meret"])
print(vissza["kesz"], vissza["rekord"])
print($szint in vissza, "$szint" in vissza)
print(vissza == palya)
""",
    ),
    (
        "Az utolsó sor nálad `True`. Már egyetlen megváltozott érték is elég ahhoz, hogy a két szótár ne legyen egyenlő.",
        """
import json

palya = {"nev": "$nev", "meret": ($a, $b), "kesz": False, "rekord": None, $szint: "$cim"}
vissza = json.loads(json.dumps(palya))
print(vissza["meret"])
print(vissza["kesz"], vissza["rekord"])
print($szint in vissza, "$szint" in vissza)
print(True)
""",
    ),
    (
        "A JSON írásmódját írtad le. A `loads` után már Python-értékek vannak: `False` és `None`.",
        """
import json

palya = {"nev": "$nev", "meret": ($a, $b), "kesz": False, "rekord": None, $szint: "$cim"}
vissza = json.loads(json.dumps(palya))
print(vissza["meret"])
print("false null")
print($szint in vissza, "$szint" in vissza)
print(vissza == palya)
""",
    ),
]


def make(rng):
    a, b = rng.sample(range(8, 40), 2)
    return {
        "nev": rng.choice(["Erdő", "Barlang", "Kikötő"]),
        "cim": rng.choice(["bónusz", "titkos", "nehéz"]),
        "a": a,
        "b": b,
        "szint": rng.randint(2, 19),
    }


def cases(rng, v):
    return [{}]
