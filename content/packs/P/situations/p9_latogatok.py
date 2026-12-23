TITLE = "A számláló, amely nem nullázódhat"
CHAPTER = "P9"
OBJECTIVES = "P9.o5 P9.o6"

TASK = """
Egy múzeum látogatószámlálója két fájlból dolgozik. Az `allas.txt` egyetlen egész számot tartalmaz: hányan jártak ott a nyitás óta. A `mai.txt` soronként egy csoport létszámát, például `$minta`. A program hozzáadja a mai létszámokat az álláshoz, átírja az `allas.txt` fájlt, és kiírja: `Összesen: 1200`.

Gondolj a bajokra is:

- ha nincs `allas.txt`, ez az első nap: a számolás 0-ról indul;
- ha az `allas.txt` tartalma nem egész szám, a program `Hibás allas.txt.` üzenettel álljon le;
- ha nincs `mai.txt`, `Nincs mai.txt.` üzenettel álljon le;
- ha a `mai.txt` valamelyik sora nem egész szám, `Hibás mai.txt.` üzenettel álljon le.

Ha a program leáll, az `allas.txt` nem változhat, és nem is jöhet létre. Ha több baj is van, az `allas.txt` hibája számít.
"""
SOLUTION = """
try:
    with open("allas.txt", encoding="utf-8") as f:
        allas = int(f.read())
except FileNotFoundError:
    allas = 0
except ValueError:
    raise SystemExit("Hibás allas.txt.")

try:
    with open("mai.txt", encoding="utf-8") as f:
        for sor in f:
            allas += int(sor)
except FileNotFoundError:
    raise SystemExit("Nincs mai.txt.")
except ValueError:
    raise SystemExit("Hibás mai.txt.")

with open("allas.txt", "w", encoding="utf-8") as f:
    print(allas, file=f)
print("Összesen:", allas)
"""
WHY = """
A hiányzó és a hibás `allas.txt` nem ugyanaz. A hiányzó az első nap rendes esete, van rá jó válasz: 0. A hibásnál viszont **volt** ott valami, csak nem tudjuk elolvasni. Ha ezt is 0-nak vennénk, a program felülírná, és több év számlálása veszne el.

A két fájl külön `try` blokkot kapott, mert ugyanaz a kivételtípus más-más választ kíván. Az írás a legvégén áll, minden ellenőrzés után.
"""
MISTAKES = [
    (
        "A hibás állást 0-nak veszi, és a korábbi számot felülírja. A hiányzó fájl az első napot jelenti, a hibás tartalom nem.",
        """
try:
    with open("allas.txt", encoding="utf-8") as f:
        allas = int(f.read())
except (FileNotFoundError, ValueError):
    allas = 0

try:
    with open("mai.txt", encoding="utf-8") as f:
        for sor in f:
            allas += int(sor)
except FileNotFoundError:
    raise SystemExit("Nincs mai.txt.")
except ValueError:
    raise SystemExit("Hibás mai.txt.")

with open("allas.txt", "w", encoding="utf-8") as f:
    print(allas, file=f)
print("Összesen:", allas)
""",
    ),
    (
        "Az üzenetet csak kiírja, és 0-s kilépési kóddal végez. Aki a programot elindította, azt hiszi, minden rendben.",
        """
try:
    with open("allas.txt", encoding="utf-8") as f:
        allas = int(f.read())
except FileNotFoundError:
    allas = 0
except ValueError:
    raise SystemExit("Hibás allas.txt.")

try:
    with open("mai.txt", encoding="utf-8") as f:
        for sor in f:
            allas += int(sor)
except FileNotFoundError:
    print("Nincs mai.txt.")
except ValueError:
    raise SystemExit("Hibás mai.txt.")
else:
    with open("allas.txt", "w", encoding="utf-8") as f:
        print(allas, file=f)
    print("Összesen:", allas)
""",
    ),
    (
        "A hibás létszámot kihagyja, és a hiányos összeget elmenti. A leírás szerint ilyenkor le kell állni.",
        """
try:
    with open("allas.txt", encoding="utf-8") as f:
        allas = int(f.read())
except FileNotFoundError:
    allas = 0
except ValueError:
    raise SystemExit("Hibás allas.txt.")

try:
    with open("mai.txt", encoding="utf-8") as f:
        for sor in f:
            if sor.strip().isdecimal():
                allas += int(sor)
except FileNotFoundError:
    raise SystemExit("Nincs mai.txt.")
except ValueError:
    raise SystemExit("Hibás mai.txt.")

with open("allas.txt", "w", encoding="utf-8") as f:
    print(allas, file=f)
print("Összesen:", allas)
""",
    ),
    (
        "Csoportonként írja át az állást, ezért egy későbbi hibás sornál félig frissített szám marad a fájlban.",
        """
try:
    with open("allas.txt", encoding="utf-8") as f:
        allas = int(f.read())
except FileNotFoundError:
    allas = 0
except ValueError:
    raise SystemExit("Hibás allas.txt.")

try:
    with open("mai.txt", encoding="utf-8") as f:
        for sor in f:
            allas += int(sor)
            with open("allas.txt", "w", encoding="utf-8") as g:
                print(allas, file=g)
except FileNotFoundError:
    raise SystemExit("Nincs mai.txt.")
except ValueError:
    raise SystemExit("Hibás mai.txt.")

with open("allas.txt", "w", encoding="utf-8") as f:
    print(allas, file=f)
print("Összesen:", allas)
""",
    ),
]


def make(rng):
    return {"minta": rng.randint(3, 45)}


def cases(rng, v):
    base = rng.randint(100, 900) * 10
    good = f"{v['minta']}\n{rng.randint(1, 30)}\n"
    folders = [
        {"allas.txt": f"{base}\n", "mai.txt": good},
        {"mai.txt": good},
        {"allas.txt": "", "mai.txt": good},
        {"allas.txt": f"{base}\n"},
        {"allas.txt": f"{base}\n", "mai.txt": f"{v['minta']}\nsok\n"},
        {"allas.txt": f"{base} fő", "mai.txt": "x"},
        {},
        {"allas.txt": "0", "mai.txt": ""},
    ]
    return [{"files": files} for files in folders]
