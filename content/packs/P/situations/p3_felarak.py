TITLE = "Mennyi felár jár a csomagra?"
CHAPTER = "P3"
OBJECTIVES = "P3.o2 P3.o1 P3.o5"

TASK = """
Egy futárcég a csomagok alapdíjához felárakat számol:

- **$limit kg-nál nehezebb** csomagra $heavy Ft;
- törékeny csomagra $fragile Ft;
- szombati kézbesítésre $saturday Ft.

A program kérje be ebben a sorrendben a csomag tömegét (egész kg), hogy törékeny-e, és hogy szombati-e. A két utolsó kérdésre `igen` vagy `nem` a válasz. A kimenet egyetlen sor: `Felár: <összeg> Ft`. Ha nem jár felár, az összeg 0.
"""
SOLUTION = """
tomeg = int(input("Tömeg (kg): "))
torekeny = input("Törékeny? ") == "igen"
szombat = input("Szombati kézbesítés? ") == "igen"
felar = 0
if tomeg > $limit:
    felar = felar + $heavy
if torekeny:
    felar = felar + $fragile
if szombat:
    felar = felar + $saturday
print(f"Felár: {felar} Ft")
"""
WHY = """
A három felár független egymástól: egy nehéz, törékeny csomagra szombaton mindhárom jár. Ezért három külön `if` kell, és mindegyik **hozzáad** a már összegyűlt felárhoz. Egy `elif` lánc az első teljesülő feltételnél megállna.

**Miről ismered fel?** Tedd fel a kérdést: lehet-e két eset egyszerre igaz? Ha igen, és mindkettőnek hatása van, az esetek nem ágai egyetlen döntésnek, hanem külön döntések. Az összeg nulláról indul, így arra az esetre is van értéke, amikor egyik sem teljesül.
"""
MISTAKES = [
    (
        "Az `elif` lánc az első teljesülő feltételnél megáll, ezért egy nehéz és törékeny csomagra csak az egyik felár jár. A felárak viszont összeadódnak.",
        """
tomeg = int(input())
torekeny = input() == "igen"
szombat = input() == "igen"
felar = 0
if tomeg > $limit:
    felar = $heavy
elif torekeny:
    felar = $fragile
elif szombat:
    felar = $saturday
print(f"Felár: {felar} Ft")
""",
    ),
    (
        "A pontosan $limit kg-os csomag még nem nehezebb $limit kg-nál: a „nehezebb” jele `>`.",
        """
tomeg = int(input())
torekeny = input() == "igen"
szombat = input() == "igen"
felar = 0
if tomeg >= $limit:
    felar = felar + $heavy
if torekeny:
    felar = felar + $fragile
if szombat:
    felar = felar + $saturday
print(f"Felár: {felar} Ft")
""",
    ),
    (
        "A `nem` válasz is nem üres szöveg, tehát feltételben igaznak számít. A választ az `igen` szóval kell összehasonlítani.",
        """
tomeg = int(input())
torekeny = input()
szombat = input()
felar = 0
if tomeg > $limit:
    felar = felar + $heavy
if torekeny:
    felar = felar + $fragile
if szombat:
    felar = felar + $saturday
print(f"Felár: {felar} Ft")
""",
    ),
    (
        "Az újabb felár felülírja az előzőt. Az eddigi összeghez kell hozzáadni.",
        """
tomeg = int(input())
torekeny = input() == "igen"
szombat = input() == "igen"
felar = 0
if tomeg > $limit:
    felar = $heavy
if torekeny:
    felar = $fragile
if szombat:
    felar = $saturday
print(f"Felár: {felar} Ft")
""",
    ),
]


def make(rng):
    heavy, fragile, saturday = rng.sample([700, 900, 1200, 1500, 1800, 2500], 3)
    return {"limit": rng.choice([10, 15, 20, 30]), "heavy": heavy, "fragile": fragile, "saturday": saturday}


def cases(rng, v):
    n = v["limit"]
    rows = [
        (n + rng.randint(2, 9), "igen", "nem"),
        (n, "nem", "nem"),
        (n + 1, "nem", "nem"),
        (n - 3, "igen", "igen"),
        (n + 5, "igen", "igen"),
        (n - 1, "nem", "igen"),
        (n - 1, "igen", "nem"),
    ]
    return [{"stdin": f"{a}\n{b}\n{c}\n"} for a, b, c in rows]
