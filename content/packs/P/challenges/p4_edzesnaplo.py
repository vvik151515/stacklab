TITLE = "Hány napig tartott a lendület?"
CHAPTER = "P4"
OBJECTIVES = "P2.o1 P2.o4 P3.o2 P4.o2"

TASK = """
Valaki minden este felírja, hány kilométert futott aznap. Naponta egy sor készül: vagy egy szám, tizedesvesszővel vagy tizedesponttal (`5,2` és `5.2` is előfordul), vagy a `pihenő` szó, bármilyen kis- és nagybetűkkel. A naplót egy üres sor zárja.

Három dologra kíváncsi:

- hány kilométert futott összesen;
- melyik volt a leghosszabb időszak, amikor **egymás utáni napokon** mindig legalább **$goal km**-t futott, és ez hány nap;
- hány napot pihent.

Ha még egyetlen nap sincs a naplóban, mindhárom érték nulla. A kiírás alakját a példa mutatja.
"""
SOLUTION = """
osszes = 0.0
sorozat = 0
leghosszabb = 0
pihenok = 0

sor = input("Mai táv: ").strip().lower()
while sor != "":
    if sor == "pihenő":
        pihenok += 1
        sorozat = 0
    else:
        km = float(sor.replace(",", "."))
        osszes += km
        if km >= $goal:
            sorozat += 1
            if sorozat > leghosszabb:
                leghosszabb = sorozat
        else:
            sorozat = 0
    sor = input("Mai táv: ").strip().lower()

print(f"Összesen: {osszes:.1f} km")
print(f"Leghosszabb sorozat: {leghosszabb} nap")
print(f"Pihenőnapok: {pihenok}")
"""
WHY = """
A sorozathoz **két szám** kell: hol tart most, és mennyi volt eddig a legtöbb. A mostanit minden gyengébb nap és minden pihenőnap nullázza, a legnagyobbat semmi. Ha csak egyet használsz, a nullázással elveszik az eredmény.

A legnagyobbat rögtön a növelés után érdemes frissíteni. Aki csak a sorozat megszakadásakor nézi meg, az elveszíti azt a sorozatot, amely a napló végéig tart.

**Miről ismerhető fel legközelebb?** Az „egymás után”, a „megszakítás nélkül” és a „zsinórban” szavak azt jelzik, hogy a sorrend számít, és emlékezni kell arra, ami közvetlenül előtte történt. Ugyanez a gondolat keresi meg a leghosszabb hibátlan üzemidőt vagy a leghosszabb esőmentes időszakot.
"""
HELP = [
    "Vedd a példa naplóját, takard le egy papírral, és húzd lefelé soronként. Mit kell fejben tartanod ahhoz, hogy a végén mindhárom kérdésre válaszolj? Írd le, melyik szám mikor változik.",
    "Minden sornál ugyanaz történik: eldöntöd, pihenőnap-e; ha nem, számot csinálsz belőle; aztán frissíted a számlálókat. A kiírás csak az üres sor után jön. Írd meg először csak az összeget, futtasd, és utána add hozzá a másik kettőt.",
    "Egy `while` olvas az üres sorig, benne `if` választja szét a pihenőnapot és a számot; a vesszőt a `replace` cseréli pontra. A sorozathoz két számláló kell: a mostani, amelyet a gyenge nap nulláz, és az eddigi legnagyobb.",
]
MISTAKES = [
    (
        "A sorozat számlálója nem indul újra a gyengébb nap után, ezért az összes jó napot megszámolja.",
        """
o = 0.0
s = 0
p = 0
sor = input().strip().lower()
while sor != "":
    if sor == "pihenő":
        p += 1
    else:
        km = float(sor.replace(",", "."))
        o += km
        if km >= $goal:
            s += 1
    sor = input().strip().lower()
print(f"Összesen: {o:.1f} km")
print(f"Leghosszabb sorozat: {s} nap")
print(f"Pihenőnapok: {p}")
""",
    ),
    (
        "A napló végéig tartó sorozat kimarad, mert a legnagyobb érték csak a sorozat megszakadásakor frissül.",
        """
o = 0.0
s = 0
m = 0
p = 0
sor = input().strip().lower()
while sor != "":
    km = 0.0
    if sor == "pihenő":
        p += 1
    else:
        km = float(sor.replace(",", "."))
        o += km
    if km >= $goal:
        s += 1
    else:
        if s > m:
            m = s
        s = 0
    sor = input().strip().lower()
print(f"Összesen: {o:.1f} km")
print(f"Leghosszabb sorozat: {m} nap")
print(f"Pihenőnapok: {p}")
""",
    ),
    (
        "A pihenőnap nem szakítja meg a sorozatot, pedig aznap nem volt meg a táv.",
        """
o = 0.0
s = 0
m = 0
p = 0
sor = input().strip().lower()
while sor != "":
    if sor == "pihenő":
        p += 1
    else:
        km = float(sor.replace(",", "."))
        o += km
        if km >= $goal:
            s += 1
            if s > m:
                m = s
        else:
            s = 0
    sor = input().strip().lower()
print(f"Összesen: {o:.1f} km")
print(f"Leghosszabb sorozat: {m} nap")
print(f"Pihenőnapok: {p}")
""",
    ),
    (
        "A pontosan $goal km-es nap is beleszámít: a „legalább” jele `>=`.",
        """
o = 0.0
s = 0
m = 0
p = 0
sor = input().strip().lower()
while sor != "":
    if sor == "pihenő":
        p += 1
        s = 0
    else:
        km = float(sor.replace(",", "."))
        o += km
        if km > $goal:
            s += 1
            if s > m:
                m = s
        else:
            s = 0
    sor = input().strip().lower()
print(f"Összesen: {o:.1f} km")
print(f"Leghosszabb sorozat: {m} nap")
print(f"Pihenőnapok: {p}")
""",
    ),
]


def make(rng):
    return {"goal": rng.randint(4, 7)}


def cases(rng, v):
    goal = v["goal"]

    def good():
        return f"{goal + rng.randint(0, 3)}{rng.choice(',.')}{rng.randint(1, 9)}"

    def bad():
        return f"{goal - rng.randint(1, 3)}{rng.choice(',.')}{rng.randint(1, 9)}"

    logs = [
        [good(), good(), bad(), good(), "pihenő", good()],
        [good(), "Pihenő", good(), good()],
        [bad(), good(), good(), good()],
        [str(goal), f"{goal},0", bad()],
        ["PIHENŐ", "pihenő"],
        [],
        [good()] * 2 + [bad()] + [good()] * rng.randint(3, 5) + ["pihenő", good()],
    ]
    return [{"stdin": "\n".join([*log, ""]) + "\n"} for log in logs]
