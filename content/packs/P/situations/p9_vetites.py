TITLE = "Mikor lesz vége a filmnek?"
CHAPTER = "P9"
OBJECTIVES = "P9.o6 P9.o2"

TASK = """
Egy szabadtéri mozi pénztárosa egy programtól kérdezi, mikor ér véget a vetítés. A `film.txt` egyetlen sora a cím és a hossz percben: `$cim;$hossz`. A `kezdes.txt` a kezdés: `$ora:$perc`. A program kiírja: `$cim vége: $vege`. Éjfél után az óra újra 0-ról indul, a perc mindig két számjegy.

A pénztáros nem programozó. Mindegyik bajnál egyetlen mondatot kapjon, és a program hibát jelző kilépési kóddal álljon le:

- `Nincs film.txt.` vagy `Nincs kezdes.txt.`, ha a fájl hiányzik;
- `Hibás film.txt.`, ha nincs meg a két mező, vagy a hossz nem pozitív egész szám;
- `Hibás kezdes.txt.`, ha nem létező időpont áll benne.

Ha mindkét fájllal baj van, a `film.txt` számít.
"""
SOLUTION = """
def olvas(fajl):
    try:
        with open(fajl, encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        raise SystemExit(f"Nincs {fajl}.")


try:
    cim, szoveg = olvas("film.txt").split(";")
    hossz = int(szoveg)
    if hossz <= 0:
        raise ValueError(f"pozitív hossz kell, ez jött: {hossz}")
except ValueError:
    raise SystemExit("Hibás film.txt.")

try:
    ora, perc = olvas("kezdes.txt").split(":")
    ora, perc = int(ora), int(perc)
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError(f"nincs ilyen időpont: {ora}:{perc}")
except ValueError:
    raise SystemExit("Hibás kezdes.txt.")

vege = (ora * 60 + perc + hossz) % (24 * 60)
print(f"{cim} vége: {vege // 60}:{vege % 60:02}")
"""
WHY = """
Négy várható baj van, és mind a négynek saját mondata. A hiányzó és a hibás fájl más kivételtípus, a két fájl pedig külön `try` blokk, így mindig kiderül, melyikkel kell kezdeni valamit.

Az `olvas` kiléphet a programból, mert csak ez a főprogram használja. A `SystemExit` nem `ValueError`, ezért a külső ág nem kapja el. A saját szabályokat (pozitív hossz, létező időpont) `raise ValueError` jelzi, és ugyanaz az ág válaszol rájuk, mint az átalakítás hibáira.
"""
MISTAKES = [
    (
        "A mondat megjelenik, de a kilépési kód 0, tehát a program sikeresnek látszik. A `print` helyett `raise SystemExit` kell.",
        """
def olvas(fajl):
    try:
        with open(fajl, encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        raise SystemExit(f"Nincs {fajl}.")


try:
    cim, szoveg = olvas("film.txt").split(";")
    hossz = int(szoveg)
    if hossz <= 0:
        raise ValueError(f"pozitív hossz kell, ez jött: {hossz}")
except ValueError:
    raise SystemExit("Hibás film.txt.")

try:
    ora, perc = olvas("kezdes.txt").split(":")
    ora, perc = int(ora), int(perc)
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError(f"nincs ilyen időpont: {ora}:{perc}")
except ValueError:
    print("Hibás kezdes.txt.")
else:
    vege = (ora * 60 + perc + hossz) % (24 * 60)
    print(f"{cim} vége: {vege // 60}:{vege % 60:02}")
""",
    ),
    (
        "A 25 órás kezdést elfogadja. Az `int` nem tudja, hogy óráról van szó, ezt neked kell megnézned.",
        """
def olvas(fajl):
    try:
        with open(fajl, encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        raise SystemExit(f"Nincs {fajl}.")


try:
    cim, szoveg = olvas("film.txt").split(";")
    hossz = int(szoveg)
    if hossz <= 0:
        raise ValueError(f"pozitív hossz kell, ez jött: {hossz}")
except ValueError:
    raise SystemExit("Hibás film.txt.")

try:
    ora, perc = olvas("kezdes.txt").split(":")
    ora, perc = int(ora), int(perc)
except ValueError:
    raise SystemExit("Hibás kezdes.txt.")

vege = (ora * 60 + perc + hossz) % (24 * 60)
print(f"{cim} vége: {vege // 60}:{vege % 60:02}")
""",
    ),
    (
        "Éjfél után 24 vagy 25 óra jelenik meg. A nap végén a perceket 1440-nel osztva a maradék kell.",
        """
def olvas(fajl):
    try:
        with open(fajl, encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        raise SystemExit(f"Nincs {fajl}.")


try:
    cim, szoveg = olvas("film.txt").split(";")
    hossz = int(szoveg)
    if hossz <= 0:
        raise ValueError(f"pozitív hossz kell, ez jött: {hossz}")
except ValueError:
    raise SystemExit("Hibás film.txt.")

try:
    ora, perc = olvas("kezdes.txt").split(":")
    ora, perc = int(ora), int(perc)
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError(f"nincs ilyen időpont: {ora}:{perc}")
except ValueError:
    raise SystemExit("Hibás kezdes.txt.")

vege = (ora * 60 + perc + hossz)
print(f"{cim} vége: {vege // 60}:{vege % 60:02}")
""",
    ),
    (
        "A hiányzó fájlt is hibásnak mondja. A pénztáros így a tartalmát keresné egy fájlnak, amely nincs ott.",
        """
def olvas(fajl):
    try:
        with open(fajl, encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        raise SystemExit(f"Hibás {fajl}.")


try:
    cim, szoveg = olvas("film.txt").split(";")
    hossz = int(szoveg)
    if hossz <= 0:
        raise ValueError(f"pozitív hossz kell, ez jött: {hossz}")
except ValueError:
    raise SystemExit("Hibás film.txt.")

try:
    ora, perc = olvas("kezdes.txt").split(":")
    ora, perc = int(ora), int(perc)
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError(f"nincs ilyen időpont: {ora}:{perc}")
except ValueError:
    raise SystemExit("Hibás kezdes.txt.")

vege = (ora * 60 + perc + hossz) % (24 * 60)
print(f"{cim} vége: {vege // 60}:{vege % 60:02}")
""",
    ),
]


def make(rng):
    title, hour, minute = (
        rng.choice(["Kővirág", "Az utolsó vonat", "Tengerszem"]),
        rng.randint(19, 21),
        rng.randint(10, 50),
    )
    length = rng.randint(85, 118)
    end = hour * 60 + minute + length
    return {"cim": title, "hossz": length, "ora": hour, "perc": minute, "vege": f"{end // 60}:{end % 60:02}"}


def cases(rng, v):
    film, start = f"{v['cim']};{v['hossz']}\n", f"{v['ora']}:{v['perc']}\n"
    folders = [
        {"film.txt": film, "kezdes.txt": start},
        {"film.txt": film},
        {"kezdes.txt": start},
        {"film.txt": f"{v['cim']}\n", "kezdes.txt": start},
        {"film.txt": f"{v['cim']};0\n", "kezdes.txt": "25:00"},
        {"film.txt": film, "kezdes.txt": "25:00"},
        {"film.txt": film, "kezdes.txt": "20 óra"},
        {"film.txt": "Éjféli matiné;95", "kezdes.txt": "23:30"},
        {"film.txt": "Rövid;30", "kezdes.txt": "23:30"},
        {},
    ]
    return [{"files": files} for files in folders]
