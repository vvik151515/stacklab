TITLE = "Minden második foglalás hibás?"
CHAPTER = "D3"
OBJECTIVES = "D3.o2"
KIND = "debug"

TASK = """
Egy vendégház a foglalásait egy külföldi portáltól kapja, soronként `érkezés;név` alakban. A `foglalasok.txt` első sorai:

```text
$n1/$h1/2026;Kiss Anna
$n2/$h2/2026;Nagy Béla
```

A portál tájékoztatója szerint a dátum sorrendje **nap/hónap/év**. A program időrendbe teszi a foglalásokat, de a sorok egy részére azt írja, hogy hibás. A tulajdonos szerint „csak azokkal a sorokkal van baj, a többi jól megjelenik”.

Javítsd ki a programot. Előbb nézd meg, igaz-e, amit a tulajdonos mond. Ami valóban nem dátum, az a javítás után is hibás sor maradjon.
"""
STARTER = """
from datetime import datetime

foglalasok = []
with open("foglalasok.txt", encoding="utf-8") as f:
    for sor in f:
        sor = sor.strip()
        try:
            datum, nev = sor.split(";")
            foglalasok.append((datetime.strptime(datum, "%m/%d/%Y"), nev))
        except ValueError:
            print("Hibás sor:", sor)

for erkezes, nev in sorted(foglalasok):
    print(f"{erkezes:%Y-%m-%d} {nev}")
"""
SOLUTION = """
from datetime import datetime

foglalasok = []
with open("foglalasok.txt", encoding="utf-8") as f:
    for sor in f:
        sor = sor.strip()
        try:
            datum, nev = sor.split(";")
            foglalasok.append((datetime.strptime(datum, "%d/%m/%Y"), nev))
        except ValueError:
            print("Hibás sor:", sor)

for erkezes, nev in sorted(foglalasok):
    print(f"{erkezes:%Y-%m-%d} {nev}")
"""
WHY = """
A hibaüzenet a **jobbik** eset volt. Ahol a nap nagyobb 12-nél, ott a program szólt, mert nincs tizenharmadik hónap. Ahol a nap legfeljebb 12, ott csendben felcserélte a napot és a hónapot, és rossz dátumot írt ki. A tulajdonos éppen azokat a sorokat hitte jónak, amelyek elrontottan jelentek meg.

A javítás egyetlen helyen van: a minta `%d/%m/%Y`. Hogy ez a jó sorrend, azt nem a sorokból kell kitalálni, hanem a portál tájékoztatójából: az a biztos forrás.
"""
MISTAKES = [
    (
        "Ha az egyik minta nem illik, megpróbálja a másikat. Így eltűnik a hibaüzenet, de a 12-nél nem nagyobb napok továbbra is felcserélve jelennek meg, és most már semmi nem jelzi.",
        """
from datetime import datetime

foglalasok = []
with open("foglalasok.txt", encoding="utf-8") as f:
    for sor in f:
        sor = sor.strip()
        try:
            datum, nev = sor.split(";")
            try:
                erkezes = datetime.strptime(datum, "%m/%d/%Y")
            except ValueError:
                erkezes = datetime.strptime(datum, "%d/%m/%Y")
            foglalasok.append((erkezes, nev))
        except ValueError:
            print("Hibás sor:", sor)

for erkezes, nev in sorted(foglalasok):
    print(f"{erkezes:%Y-%m-%d} {nev}")
""",
    ),
    (
        "Csak a kiírást fordította meg. A beolvasott időpont ettől még rossz, a sorrend is, és a 12-nél nagyobb napok továbbra is hibásak.",
        """
from datetime import datetime

foglalasok = []
with open("foglalasok.txt", encoding="utf-8") as f:
    for sor in f:
        sor = sor.strip()
        try:
            datum, nev = sor.split(";")
            foglalasok.append((datetime.strptime(datum, "%m/%d/%Y"), nev))
        except ValueError:
            print("Hibás sor:", sor)

for erkezes, nev in sorted(foglalasok):
    print(f"{erkezes:%Y-%d-%m} {nev}")
""",
    ),
]


def make(rng):
    return {
        "n1": f"{rng.randint(1, 5):02}",
        "h1": f"{rng.randint(6, 9):02}",
        "n2": rng.randint(15, 28),
        "h2": f"{rng.randint(6, 9):02}",
    }


def cases(rng, v):
    a, b = rng.randint(1, 12), rng.randint(1, 12)
    first = [f"{v['n1']}/{v['h1']}/2026;Kiss Anna", f"{v['n2']}/{v['h2']}/2026;Nagy Béla", "31/06/2026;Tóth Cili"]
    second = [f"{a:02}/08/2026;Dóra", f"{b:02}/07/2026;Ede", "07/13/2026;Fanni", "később;Gábor"]
    third = ["01/12/2026;Hanna", "12/01/2027;Imre", "29/02/2027;Juli", "02/11/2026"]
    fourth = [f"{rng.randint(1, 28):02}/{rng.randint(1, 12):02}/2027;{nev}" for nev in ("Kati", "Lili", "Misi", "Nóra")]
    return [{"files": {"foglalasok.txt": "\n".join(rows) + "\n"}} for rows in (first, second, third, fourth)]
