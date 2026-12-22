TITLE = "Mit szeretne a nyomtató?"
CHAPTER = "I5a"
OBJECTIVES = "I5a.o1"

TASK = """
Egy iroda nyomtatója angol üzeneteket küld a kollégáknak. Írj egy `teendo(uzenet)` függvényt, amely magyarul megmondja, mit kell tenni. Az üzenetek alakja:

- `"Tray 2: expected A4, got A5"`: a rekeszben más papír van, mint kellene. A válasz: `"2. rekesz: A5 helyett A4 kell"`
- `"Tray 1: paper is missing"`: a válasz: `"1. rekesz: nincs papír"`
- `"Toner is running low: 8% left"`: a válasz: `"festék rendelése (8%)"`
- minden másra: `"szerelő kell"`

A program végén írd ki a választ ezekre az üzenetekre, külön sorokba: `$uzenetek`
"""
SOLUTION = """
def teendo(uzenet):
    hol, _, mi = uzenet.partition(": ")
    if hol.startswith("Tray ") and mi.startswith("expected "):
        kell, _, van = mi.removeprefix("expected ").partition(", got ")
        return f"{hol.removeprefix('Tray ')}. rekesz: {van} helyett {kell} kell"
    if hol.startswith("Tray ") and mi == "paper is missing":
        return f"{hol.removeprefix('Tray ')}. rekesz: nincs papír"
    if hol == "Toner is running low":
        return f"festék rendelése ({mi.removesuffix(' left')})"
    return "szerelő kell"


for uzenet in $uzenetek:
    print(teendo(uzenet))
"""
WHY = """
Az üzenet két részből áll: a kettőspont előtt az, **ki** szól, utána az, **mi** a baj. Az *expected … got …* sorrendje kötött: előbb a várt, aztán a kapott. A magyar mondat éppen fordítva sorolja fel őket, ezért könnyű felcserélni.

A *running low* azt jelenti: fogyóban van, tehát még nem fogyott el. A *left* itt nem „bal”, hanem „maradt”.
"""
MISTAKES = [
    (
        "Felcserélte a várt és a kapott papírt: az expected után áll az, ami kellene.",
        """
def teendo(uzenet):
    hol, _, mi = uzenet.partition(": ")
    if hol.startswith("Tray ") and mi.startswith("expected "):
        van, _, kell = mi.removeprefix("expected ").partition(", got ")
        return f"{hol.removeprefix('Tray ')}. rekesz: {van} helyett {kell} kell"
    if hol.startswith("Tray ") and mi == "paper is missing":
        return f"{hol.removeprefix('Tray ')}. rekesz: nincs papír"
    if hol == "Toner is running low":
        return f"festék rendelése ({mi.removesuffix(' left')})"
    return "szerelő kell"

for uzenet in $uzenetek:
    print(teendo(uzenet))
""",
    ),
    (
        "Az ismeretlen üzenetre is papírhiányt jelez, mert csak a rekesz nevét nézi.",
        """
def teendo(uzenet):
    hol, _, mi = uzenet.partition(": ")
    if hol.startswith("Tray ") and mi.startswith("expected "):
        kell, _, van = mi.removeprefix("expected ").partition(", got ")
        return f"{hol.removeprefix('Tray ')}. rekesz: {van} helyett {kell} kell"
    if hol.startswith("Tray "):
        return f"{hol.removeprefix('Tray ')}. rekesz: nincs papír"
    if hol == "Toner is running low":
        return f"festék rendelése ({mi.removesuffix(' left')})"
    return "szerelő kell"

for uzenet in $uzenetek:
    print(teendo(uzenet))
""",
    ),
]


def make(rng):
    want, got = rng.sample(["A3", "A4", "A5", "B5"], 2)
    one, two = rng.sample(range(1, 6), 2)
    lines = [
        f"Tray {one}: expected {want}, got {got}",
        f"Tray {two}: paper is missing",
        f"Toner is running low: {rng.randint(2, 19)}% left",
        f"Tray {two}: cover was not closed",
    ]
    rng.shuffle(lines)
    return {"uzenetek": lines}


def cases(rng, v):
    more = ["Tray 12: expected envelope, got plain paper", "Printer is offline"]
    return [{"call": f"teendo({text!r})"} for text in [*v["uzenetek"], *more]]
