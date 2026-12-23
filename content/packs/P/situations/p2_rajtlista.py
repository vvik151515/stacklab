TITLE = "Eredménylista egymás alá igazítva"
CHAPTER = "P2"
OBJECTIVES = "P2.o5 P2.o2"

TASK = """
Egy falusi futóverseny eredményeit egyforma alakú sorokba nyomtatják, hogy az oszlopok egymás alá kerüljenek. A program kérje be sorban:

1. a futó rajtszámát;
2. a futó nevét, amelynek a szélén szóközök is lehetnek;
3. az idejét egész másodpercben.

Írjon ki egyetlen sort, amelyet két függőleges vonal határol, például: `$example`

- a rajtszám 4 karakter széles, jobbra igazítva, utána egy szóköz;
- a név $width karakter széles, balra igazítva;
- az idő perc és másodperc, kettősponttal; a másodperc mindig két számjegy.
"""
SOLUTION = """
rajtszam = int(input("Rajtszám: "))
nev = input("Név: ").strip()
ido = int(input("Idő (s): "))
print(f"|{rajtszam:>4} {nev:<$width}{ido // 60}:{ido % 60:02d}|")
"""
WHY = """
Minden oszlophoz egy szélesség és egy irány tartozik: a számok jobbra, a nevek balra igazodnak. A szélességet a leíró tölti ki szóközzel, ezért más hosszú névnél sem csúszik el a következő oszlop. A `:02d` akkor számít, amikor a másodperc tíznél kisebb: nélküle a 12 perc 5 másodpercből `12:5` lenne.
"""
MISTAKES = [
    (
        "Tíznél kisebb másodpercnél hiányzik a nulla: a `:02d` egészíti ki két számjegyre.",
        """
rajtszam = int(input())
nev = input().strip()
ido = int(input())
print(f"|{rajtszam:>4} {nev:<$width}{ido // 60}:{ido % 60}|")
""",
    ),
    (
        "A nevek szélén szóközök maradtak, és ezek is beleszámítanak az oszlop szélességébe.",
        """
rajtszam = int(input())
nev = input()
ido = int(input())
print(f"|{rajtszam:>4} {nev:<$width}{ido // 60}:{ido % 60:02d}|")
""",
    ),
    (
        "A név jobbra igazodik, pedig balra kellene: a `<` jel balra, a `>` jobbra igazít.",
        """
rajtszam = int(input())
nev = input().strip()
ido = int(input())
print(f"|{rajtszam:>4} {nev:>$width}{ido // 60}:{ido % 60:02d}|")
""",
    ),
]
NAMES = ["Kis Ede", "Nagy Lili", "Tóth Bence", "Szabó Zsófia", "Papp Áron", "Vass Dorka"]


def make(rng):
    width = rng.randint(14, 20)
    number, name, minutes = rng.randint(5, 99), rng.choice(NAMES), rng.randint(11, 29)
    return {"width": width, "example": f"|{number:>4} {name:<{width}}{minutes}:07|"}


def cases(rng, v):
    def one(number, name, seconds):
        return {"stdin": f"{number}\n{name}\n{seconds}"}

    a, b, c, d = rng.sample(NAMES, 4)
    return [
        one(rng.randint(10, 99), a, 60 * rng.randint(12, 25) + rng.randint(11, 59)),
        one(rng.randint(100, 999), f" {b} ", 60 * rng.randint(12, 25) + rng.randint(1, 9)),
        one(rng.randint(1, 9), c, 60 * rng.randint(9, 9) + rng.randint(10, 59)),
        one(rng.randint(1000, 2000), f"{d}  ", 60 * rng.randint(12, 25)),
    ]
