TITLE = "A leghosszabb túlmelegedés"
CHAPTER = "P4"
OBJECTIVES = "P4.o1 P4.o2"

TASK = """
A gépterem hőmérőjének méréseit soronként írják be a programba, egész fokban; üres sor jelzi a végét. Egy-egy kiugró érték nem baj, a **tartós** meleg viszont igen. Ezért azt kell megtudni, hogy legfeljebb hány *egymást követő* mérés volt **$limit foknál melegebb**.

Írd ki a mérések számát és a leghosszabb meleg szakasz hosszát.
"""
SOLUTION = """
meresek = 0
szakasz = 0
leghosszabb = 0
sor = input("Hőmérséklet: ")
while sor != "":
    meresek += 1
    if int(sor) > $limit:
        szakasz += 1
        if szakasz > leghosszabb:
            leghosszabb = szakasz
    else:
        szakasz = 0
    sor = input("Hőmérséklet: ")
print(f"Mérések: {meresek}")
print(f"Leghosszabb meleg szakasz: {leghosszabb}")
"""
WHY = """
Két gyűjtőváltozó kell: a mostani szakasz hossza és az eddigi leghosszabb. A mostani minden meleg mérésnél nő, és nullázódik, amint egy mérés nem meleg. A leghosszabbat minden növelés után frissíteni kell, különben elvész az a szakasz, amelyik a sorozat végén ér véget.
"""
MISTAKES = [
    (
        "Ez az összes meleg mérés száma: a szakasznak újra kell indulnia, ha közbejön egy hűvösebb mérés.",
        """
meresek = 0
szakasz = 0
sor = input()
while sor != "":
    meresek += 1
    if int(sor) > $limit:
        szakasz += 1
    sor = input()
print(f"Mérések: {meresek}")
print(f"Leghosszabb meleg szakasz: {szakasz}")
""",
    ),
    (
        "Ez az utolsó szakasz hossza, nem a leghosszabbé: a legnagyobb értéket külön változóban kell megőrizni.",
        """
meresek = 0
szakasz = 0
sor = input()
while sor != "":
    meresek += 1
    if int(sor) > $limit:
        szakasz += 1
    else:
        szakasz = 0
    sor = input()
print(f"Mérések: {meresek}")
print(f"Leghosszabb meleg szakasz: {szakasz}")
""",
    ),
    (
        "A pontosan $limit fok még nem számít melegnek: a „melegebb” jele `>`.",
        """
meresek = 0
szakasz = 0
leghosszabb = 0
sor = input()
while sor != "":
    meresek += 1
    if int(sor) >= $limit:
        szakasz += 1
        if szakasz > leghosszabb:
            leghosszabb = szakasz
    else:
        szakasz = 0
    sor = input()
print(f"Mérések: {meresek}")
print(f"Leghosszabb meleg szakasz: {leghosszabb}")
""",
    ),
]


def make(rng):
    return {"limit": rng.choice([26, 27, 28, 30])}


def cases(rng, v):
    n = v["limit"]

    def readings(pattern):  # m: warm, h: cool, =: exactly the limit
        value = {"m": lambda: n + rng.randint(1, 5), "h": lambda: n - rng.randint(1, 6), "=": lambda: n}
        return {"stdin": "".join(f"{value[c]()}\n" for c in pattern) + "\n"}

    return [
        readings("hmmmhmmh"),
        readings("hmhmmmm"),
        readings("mm=mhh"),
        readings("hhh=h"),
        readings("m"),
        {"stdin": "\n"},
    ]
