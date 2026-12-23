TITLE = "Az edző listája"
CHAPTER = "E2a"
OBJECTIVES = "E2a.o2"
KIND = "read"

TASK = """
Egy műugróedző kapott egy függvényt, amely a legnagyobb pontszámokat választja ki. A magyarázat szerint *„a kapott lista változatlan marad”*. A programban utána még új eredményt is felvesz.

Olvasd el a kódot, ne a magyarázatot, és írd le, mit ír ki a program. Ne futtasd. Vezesd papíron, mi van a `pontok` listában **minden** sor után.
"""
SOLUTION = """
def legjobbak(eredmenyek, hany):
    eredmenyek.sort(reverse=True)
    return eredmenyek[:hany]


pontok = $pontok
print(legjobbak(pontok, $hany))
pontok.append($uj)
print(pontok)
print(legjobbak(pontok, 1))
print(pontok[-1])
"""
WHY = """
A `sort` magát a kapott listát rendezi át, és az `eredmenyek` név ugyanarra a listára mutat, mint a `pontok`. A magyarázat tehát téved: az első hívás után a `pontok` már csökkenő sorrendben áll.

Az új eredmény a végére kerül, ezért a második kiírásban még ott van. A második hívás újra rendez, és az utolsó sorban már a legkisebb érték áll, nem az utoljára felvett.
"""
MISTAKES = [
    (
        "Elhitte a magyarázatot: a lista nála az eredeti sorrendben maradt.",
        """
def legjobbak(eredmenyek, hany):
    return sorted(eredmenyek, reverse=True)[:hany]


pontok = $pontok
print(legjobbak(pontok, $hany))
pontok.append($uj)
print(pontok)
print(legjobbak(pontok, 1))
print(pontok[-1])
""",
    ),
    (
        "Az első hívás hatását látta, a másodikét nem: az utolsó sorban az utoljára felvett értéket várta.",
        """
def legjobbak(eredmenyek, hany):
    eredmenyek.sort(reverse=True)
    return eredmenyek[:hany]


pontok = $pontok
print(legjobbak(pontok, $hany))
pontok.append($uj)
print(pontok)
print(legjobbak(list(pontok), 1))
print(pontok[-1])
""",
    ),
    (
        "Azt hitte, a függvény a listát rövidíti meg, és csak a legjobbak maradnak benne.",
        """
def legjobbak(eredmenyek, hany):
    eredmenyek.sort(reverse=True)
    del eredmenyek[hany:]
    return list(eredmenyek)


pontok = $pontok
print(legjobbak(pontok, $hany))
pontok.append($uj)
print(pontok)
print(legjobbak(pontok, 1))
print(pontok[-1])
""",
    ),
]


def make(rng):
    values = rng.sample(range(40, 99), 4)
    while values == sorted(values, reverse=True):
        rng.shuffle(values)
    return {"pontok": values, "hany": rng.choice([2, 3]), "uj": rng.randint(min(values) + 1, max(values) - 1)}


def cases(rng, v):
    return [{}]
