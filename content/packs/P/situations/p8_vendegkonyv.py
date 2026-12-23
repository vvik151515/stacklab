TITLE = "A vendégkönyv"
CHAPTER = "P8"
OBJECTIVES = "P8.o1 P8.o3"

TASK = """
Egy kiállítás vendégkönyve a `vendegkonyv.txt`: soronként egy név. A fájl már létezik, de lehet üres. A bejáratnál álló gépen egymás után írják be a neveket, a nap végén egy üres sort.

- Ha egy név pontosan így már szerepel (akár ma írták be), a program ezt írja: `Már szerepel: Anna`, és a fájl ne változzon.
- Különben a név kerüljön új sorba a fájl végére. A korábbi vendégek maradjanak meg.
- A végén írja ki, hányan vannak összesen: `Vendégek száma: $db`.
"""
SOLUTION = r"""
with open("vendegkonyv.txt", encoding="utf-8") as f:
    sorok = f.read().splitlines()

while True:
    nev = input()
    if not nev:
        break
    if nev in sorok:
        print("Már szerepel:", nev)
        continue
    with open("vendegkonyv.txt", "a", encoding="utf-8") as f:
        f.write(nev + "\n")
    sorok.append(nev)
print("Vendégek száma:", len(sorok))
"""
WHY = r"""
Olvasni és hozzáfűzni is kell, ezért kétféleképpen nyitjuk meg a fájlt: az elején egyszer olvasásra, és minden új névnél `"a"` móddal. Ha a gép áramszünet miatt leáll, az addig beírt nevek így már a lemezen vannak.

A sorokat sorvége jel nélkül kell összehasonlítani, és teljes sorokat, nem a szöveg részleteit: az `Anna` benne van az `Annamari` névben, mégsem ugyanaz a vendég. A ma beírt név a listába is bekerül, különben a második beírása nem derülne ki.
"""
MISTAKES = [
    (
        'A korábbi vendégek eltűnnek: a `"w"` mód minden megnyitáskor kiüríti a fájlt.',
        r"""
with open("vendegkonyv.txt", encoding="utf-8") as f:
    sorok = f.read().splitlines()

while True:
    nev = input()
    if not nev:
        break
    if nev in sorok:
        print("Már szerepel:", nev)
        continue
    with open("vendegkonyv.txt", "w", encoding="utf-8") as f:
        f.write(nev + "\n")
    sorok.append(nev)
print("Vendégek száma:", len(sorok))
""",
    ),
    (
        "Az új nevek nem külön sorba kerülnek: a `write` nem tesz hozzá sorvége jelet.",
        r"""
with open("vendegkonyv.txt", encoding="utf-8") as f:
    sorok = f.read().splitlines()

while True:
    nev = input()
    if not nev:
        break
    if nev in sorok:
        print("Már szerepel:", nev)
        continue
    with open("vendegkonyv.txt", "a", encoding="utf-8") as f:
        f.write(nev)
    sorok.append(nev)
print("Vendégek száma:", len(sorok))
""",
    ),
    (
        "A teljes szövegben keres, ezért egy hosszabb név részletét is megtalálja.",
        r"""
with open("vendegkonyv.txt", encoding="utf-8") as f:
    sorok = f.read().splitlines()

while True:
    nev = input()
    if not nev:
        break
    if nev in "\n".join(sorok):
        print("Már szerepel:", nev)
        continue
    with open("vendegkonyv.txt", "a", encoding="utf-8") as f:
        f.write(nev + "\n")
    sorok.append(nev)
print("Vendégek száma:", len(sorok))
""",
    ),
    (
        "A sorvége jellel együtt hasonlít, ezért a már szereplő nevet is újra felveszi.",
        r"""
with open("vendegkonyv.txt", encoding="utf-8") as f:
    sorok = list(f)

while True:
    nev = input()
    if not nev:
        break
    if nev in sorok:
        print("Már szerepel:", nev)
        continue
    with open("vendegkonyv.txt", "a", encoding="utf-8") as f:
        f.write(nev + "\n")
    sorok.append(nev)
print("Vendégek száma:", len(sorok))
""",
    ),
    (
        "A ma beírt nevet nem jegyzi meg, ezért ugyanaz a vendég kétszer is bekerülhet.",
        r"""
with open("vendegkonyv.txt", encoding="utf-8") as f:
    sorok = f.read().splitlines()

while True:
    nev = input()
    if not nev:
        break
    if nev in sorok:
        print("Már szerepel:", nev)
        continue
    with open("vendegkonyv.txt", "a", encoding="utf-8") as f:
        f.write(nev + "\n")
with open("vendegkonyv.txt", encoding="utf-8") as f:
    print("Vendégek száma:", len(f.read().splitlines()))
""",
    ),
]


def make(rng):
    return {"db": rng.randint(4, 9)}


def cases(rng, v):
    names = ["Béla", "Kis Csaba", "Dorottya", "Emese", "Ferenc", "Gizella", "Hanna"]
    many = rng.sample(names, 3) + ["Annamari"]

    def day(book, *typed):
        return {
            "files": {"vendegkonyv.txt": "".join(f"{n}\n" for n in book)},
            "stdin": "".join(f"{n}\n" for n in typed) + "\n",
        }

    return [
        day(many, "Anna", "Zita"),
        day(many, many[0], "Lajos", "Lajos"),
        day([], "Zita", "Zeta Pál"),
        day(["Zita"], "Zita"),
        day(["Zita"]),
    ]
