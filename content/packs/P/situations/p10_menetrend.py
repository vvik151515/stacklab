TITLE = "Három szinttel lejjebb"
CHAPTER = "P10"
OBJECTIVES = "P10.o3"
KIND = "read"

TASK = """
Egy buszmenetrend három szinten van egymásban. Olvasd végig a programot, és írd le pontosan, mit ír ki. Minden lépésnél kérdezd meg: most szótár van a kezemben, vagy lista?
"""
SOLUTION = """
adat = {
    "vonalak": [
        {"szam": "$x", "megallok": [{"nev": "Főtér", "ido": [$a, $b]}, {"nev": "Strand", "ido": [$c]}]},
        {"szam": "$y", "megallok": [{"nev": "Kórház", "ido": []}, {"nev": "Piac", "ido": [$d, $e, $g]}]},
    ]
}
print(adat["vonalak"][1]["megallok"][1]["ido"][0])
print(len(adat["vonalak"][0]["megallok"]))
for vonal in adat["vonalak"]:
    darab = 0
    for megallo in vonal["megallok"]:
        darab += len(megallo["ido"])
    print(vonal["szam"], darab)
print(adat["vonalak"][0]["megallok"][-1]["nev"])
"""
WHY = """
Az első sor útja: a `vonalak` listából az 1-es sorszámú vonal (ez a második, a `$y`), abból a második megálló, a Piac, és az első időpontja: `$d`.

A `darab` minden vonalnál nulláról indul, ezért külön számolja a két vonalat. A Kórház üres listája nullával járul hozzá.

A `[-1]` a lista utolsó eleme, a mögötte álló `["nev"]` pedig már a megálló szótárából vesz ki egy értéket.
"""
MISTAKES = [
    (
        "Az `[1]` nem az első, hanem a második elem: a sorszámok nullától indulnak.",
        """
adat = {
    "vonalak": [
        {"szam": "$x", "megallok": [{"nev": "Főtér", "ido": [$a, $b]}, {"nev": "Strand", "ido": [$c]}]},
        {"szam": "$y", "megallok": [{"nev": "Kórház", "ido": []}, {"nev": "Piac", "ido": [$d, $e, $g]}]},
    ]
}
print(adat["vonalak"][0]["megallok"][0]["ido"][0])
print(len(adat["vonalak"][0]["megallok"]))
for vonal in adat["vonalak"]:
    darab = 0
    for megallo in vonal["megallok"]:
        darab += len(megallo["ido"])
    print(vonal["szam"], darab)
print(adat["vonalak"][0]["megallok"][-1]["nev"])
""",
    ),
    (
        "A darabszám a második vonalnál az elsőét is tartalmazza nálad. A `darab = 0` a külső cikluson belül áll, ezért minden vonalnál újraindul.",
        """
adat = {
    "vonalak": [
        {"szam": "$x", "megallok": [{"nev": "Főtér", "ido": [$a, $b]}, {"nev": "Strand", "ido": [$c]}]},
        {"szam": "$y", "megallok": [{"nev": "Kórház", "ido": []}, {"nev": "Piac", "ido": [$d, $e, $g]}]},
    ]
}
print(adat["vonalak"][1]["megallok"][1]["ido"][0])
print(len(adat["vonalak"][0]["megallok"]))
darab = 0
for vonal in adat["vonalak"]:
    for megallo in vonal["megallok"]:
        darab += len(megallo["ido"])
    print(vonal["szam"], darab)
print(adat["vonalak"][0]["megallok"][-1]["nev"])
""",
    ),
    (
        "A megállókat számoltad, nem az időpontokat. A `len` itt a megálló `ido` listáját kapja.",
        """
adat = {
    "vonalak": [
        {"szam": "$x", "megallok": [{"nev": "Főtér", "ido": [$a, $b]}, {"nev": "Strand", "ido": [$c]}]},
        {"szam": "$y", "megallok": [{"nev": "Kórház", "ido": []}, {"nev": "Piac", "ido": [$d, $e, $g]}]},
    ]
}
print(adat["vonalak"][1]["megallok"][1]["ido"][0])
print(len(adat["vonalak"][0]["megallok"]))
for vonal in adat["vonalak"]:
    darab = 0
    for megallo in vonal["megallok"]:
        darab += 1
    print(vonal["szam"], darab)
print(adat["vonalak"][0]["megallok"][-1]["nev"])
""",
    ),
]


def make(rng):
    x, y = rng.sample(range(2, 60), 2)
    a, b, c, d, e, g = rng.sample(range(5, 59), 6)
    return {"x": x, "y": y, "a": a, "b": b, "c": c, "d": d, "e": e, "g": g}


def cases(rng, v):
    return [{}]
