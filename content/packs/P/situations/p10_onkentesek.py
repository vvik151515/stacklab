TITLE = "Önkéntesek hétről hétre"
CHAPTER = "P10"
OBJECTIVES = "P10.o2 P7.o5"

TASK = """
Egy ételosztó a hét sorszámához halmazban tartja az önkéntesek nevét: `{$het: {"$a", "$b"}}`. Ezt JSON-szövegként küldik tovább, és a másik oldalon ugyanilyen szótárt szeretnének.

Írj két függvényt:

- `szovegge(beosztas)` a szótárból JSON-szöveget készít. Az ékezetek maradjanak olvashatók, a nevek ábécérendben;
- `vissza(szoveg)` a szövegből visszaadja az **eredetivel egyenlő** szótárt.

A program végén próbáld ki: írd ki a `vissza(szovegge({$het: {"$a", "$b"}})) == {$het: {"$a", "$b"}}` értékét.
"""
SOLUTION = """
import json


def szovegge(beosztas):
    leirhato = {}
    for het, nevek in beosztas.items():
        leirhato[het] = sorted(nevek)
    return json.dumps(leirhato, ensure_ascii=False)


def vissza(szoveg):
    beosztas = {}
    for het, nevek in json.loads(szoveg).items():
        beosztas[int(het)] = set(nevek)
    return beosztas


print(vissza(szovegge({$het: {"$a", "$b"}})) == {$het: {"$a", "$b"}})
"""
WHY = """
Két dolog nem fér bele a JSON-ba: a halmaz és a szám kulcs. A halmaznál a `dumps` szól (`TypeError`), a kulcsnál viszont **nem**: csendben szöveggé alakítja. Ezért a második hibát csak az oda-vissza próba mutatja meg.

A `szovegge` a kapott szótárt nem írja át, hanem újat készít. Ha helyben cserélné a halmazokat listára, a hívó adata romlana el.
"""
MISTAKES = [
    (
        "A hetek sorszáma szövegként jött vissza. A `dumps` nem szólt, de a `12` és a `'12'` nem ugyanaz a kulcs.",
        """
import json


def szovegge(beosztas):
    leirhato = {}
    for het, nevek in beosztas.items():
        leirhato[het] = sorted(nevek)
    return json.dumps(leirhato, ensure_ascii=False)


def vissza(szoveg):
    beosztas = {}
    for het, nevek in json.loads(szoveg).items():
        beosztas[het] = set(nevek)
    return beosztas


print(vissza(szovegge({$het: {"$a", "$b"}})) == {$het: {"$a", "$b"}})
""",
    ),
    (
        "A nevek listaként jöttek vissza. Egy lista sosem egyenlő egy halmazzal, akkor sem, ha ugyanazok az elemei.",
        """
import json


def szovegge(beosztas):
    leirhato = {}
    for het, nevek in beosztas.items():
        leirhato[het] = sorted(nevek)
    return json.dumps(leirhato, ensure_ascii=False)


def vissza(szoveg):
    beosztas = {}
    for het, nevek in json.loads(szoveg).items():
        beosztas[int(het)] = nevek
    return beosztas


print(vissza(szovegge({$het: {"$a", "$b"}})) == {$het: {"$a", "$b"}})
""",
    ),
    (
        "A `szovegge` a hívó szótárában cseréli le a halmazokat listára. A JSON jó, de a program további része már listákat talál.",
        """
import json


def szovegge(beosztas):
    leirhato = beosztas
    for het, nevek in beosztas.items():
        leirhato[het] = sorted(nevek)
    return json.dumps(leirhato, ensure_ascii=False)


def vissza(szoveg):
    beosztas = {}
    for het, nevek in json.loads(szoveg).items():
        beosztas[int(het)] = set(nevek)
    return beosztas


print(vissza(szovegge({$het: {"$a", "$b"}})) == {$het: {"$a", "$b"}})
""",
    ),
]


def _data(names, weeks):
    return (
        "{" + ", ".join(f"{w}: {{{', '.join(repr(n) for n in names[k : k + 2])}}}" for k, w in enumerate(weeks)) + "}"
    )


def make(rng):
    a, b, c, d = rng.sample(["Ágnes", "Őze", "Csaba", "Ödön", "Éva", "Tünde", "Pál"], 4)
    return {"a": a, "b": b, "c": c, "d": d, "het": rng.randint(2, 50)}


def cases(rng, v):
    names = [v["a"], v["b"], v["c"], v["d"]]
    one, more = _data(names, [v["het"]]), _data(names, sorted(rng.sample(range(1, 53), 3)))
    calls = [
        f"vissza(szovegge({one})) == {one}",
        f"vissza(szovegge({more})) == {more}",
        f"szovegge({one})",
        "vissza(szovegge({}))",
        f"[(x := {more}), szovegge(x), x == {more}][2]",
    ]
    return [{"call": call} for call in calls]
