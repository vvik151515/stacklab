TITLE = "Mikor ér rá mindenki?"
CHAPTER = "F2"
OBJECTIVES = "F2.o4"

TASK = """
Egy kosárcsapat naptára egyetlen számban tárolja, ki melyik napokon ér rá. A hétfő az 1, a kedd a 2, a szerda a 4, a csütörtök a 8, a péntek a 16, a szombat a 32, a vasárnap a 64. Aki hétfőn és szerdán ér rá, annak a száma 5.

Írj egy `kozos(szamok)` függvényt, amely azoknak a napoknak a listáját adja, amikor **mindenki** ráér. A nevek: `"hétfő"`, `"kedd"`, `"szerda"`, `"csütörtök"`, `"péntek"`, `"szombat"`, `"vasárnap"`, ebben a sorrendben. Ha nincs egyetlen játékos sem, az eredmény üres lista.

A program végén írd ki az eredményt ezekre: `$szamok`
"""
SOLUTION = """
NAPOK = ["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap"]


def kozos(szamok):
    if not szamok:
        return []
    egyutt = szamok[0]
    for szam in szamok:
        egyutt = egyutt & szam
    return [nap for hely, nap in enumerate(NAPOK) if egyutt & 1 << hely]


print(kozos($szamok))
"""
WHY = """
Hét igen–nem adat egy számban: ezek jelzőbitek. A „mindenki ráér” bitenként az `&`: csak ott marad 1, ahol minden számban 1 volt. A végén naponként egy maszkkal nézed meg, melyik bit maradt meg.

Bitek nélkül hét külön összehasonlítás kellene minden játékosra. Ugyanez a gondolat rejlik a hálózati maszkokban és a jogosultságokban is.
"""
MISTAKES = [
    (
        "Vagy kapcsolatot használ: azokat a napokat adja, amikor legalább egy ember ráér.",
        """
NAPOK = ["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap"]

def kozos(szamok):
    egyutt = 0
    for szam in szamok:
        egyutt = egyutt | szam
    return [nap for hely, nap in enumerate(NAPOK) if egyutt & 1 << hely]

print(kozos($szamok))
""",
    ),
    (
        "Bitművelet helyett and szerepel, ezért csak az utolsó játékos napjai számítanak.",
        """
NAPOK = ["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap"]

def kozos(szamok):
    if not szamok:
        return []
    egyutt = szamok[0]
    for szam in szamok:
        egyutt = egyutt and szam
    return [nap for hely, nap in enumerate(NAPOK) if egyutt & 1 << hely]

print(kozos($szamok))
""",
    ),
    (
        "A maszk a nap sorszáma, nem a hozzá tartozó bit.",
        """
NAPOK = ["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap"]

def kozos(szamok):
    if not szamok:
        return []
    egyutt = szamok[0]
    for szam in szamok:
        egyutt = egyutt & szam
    return [nap for hely, nap in enumerate(NAPOK) if egyutt & hely]

print(kozos($szamok))
""",
    ),
]


def make(rng):
    common = 1 << rng.randint(0, 6) | 1 << rng.randint(0, 6)
    return {"szamok": [common | rng.randint(0, 127) for _ in range(3)]}


def cases(rng, v):
    lists = [v["szamok"], [5, 84, 6], [127, 64], [1, 2], [32], [], [rng.randint(0, 127) for _ in range(2)]]
    return [{"call": f"kozos({x})"} for x in lists]
