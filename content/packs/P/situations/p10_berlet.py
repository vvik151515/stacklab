TITLE = "Mi marad meg egy táblázatban?"
CHAPTER = "P10"
OBJECTIVES = "P10.o6 P10.o1"
KIND = "read"

TASK = """
Valaki egy sportközpont bérleteit CSV-ben szeretné tárolni. Egyetlen rekordot kipróbált: kiírta, és rögtön vissza is olvasta. Olvasd végig a programot, és írd le pontosan, mit ír ki.
"""
SOLUTION = """
import csv

berlet = {"nev": "$nev", "alkalom": $alkalom, "sportok": ["$s1", "$s2"], "fizetve": False, "lejar": None}
with open("berletek.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.DictWriter(f, fieldnames=list(berlet))
    iro.writeheader()
    iro.writerow(berlet)

with open("berletek.csv", encoding="utf-8", newline="") as f:
    vissza = list(csv.DictReader(f))[0]
print(vissza["alkalom"] * 2)
print(len(vissza["sportok"]) == 2, vissza["lejar"] == "")
if vissza["fizetve"]:
    print("beengedjük")
else:
    print("fizetnie kell")
"""
WHY = """
A CSV-ben minden mező szöveg, ezért négy értékből négy másik lett:

- a `$alkalom` szövegként jön vissza, és egy szöveg kétszerese ismétlés: `$alkalom$alkalom`;
- a listából egyetlen hosszú szöveg lett, a hossza a betűk száma, nem 2;
- a `None` helyére üres mező kerül, vagyis üres szöveg;
- a `False` szövegként `"False"`. Ez nem üres szöveg, ezért a feltételben **igaz**, és a program fizetés nélkül beenged valakit.

A program sehol nem állt meg. Lista, igaz-hamis érték vagy hiányzó érték esetén ezért jobb a JSON: ott mind a négy megmaradna.
"""
MISTAKES = [
    (
        "Az `'False'` szöveget hamisnak vetted. Feltételben csak az üres szöveg hamis, ez pedig ötbetűs.",
        """
import csv

berlet = {"nev": "$nev", "alkalom": $alkalom, "sportok": ["$s1", "$s2"], "fizetve": False, "lejar": None}
with open("berletek.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.DictWriter(f, fieldnames=list(berlet))
    iro.writeheader()
    iro.writerow(berlet)

with open("berletek.csv", encoding="utf-8", newline="") as f:
    vissza = list(csv.DictReader(f))[0]
vissza["fizetve"] = False
print(vissza["alkalom"] * 2)
print(len(vissza["sportok"]) == 2, vissza["lejar"] == "")
if vissza["fizetve"]:
    print("beengedjük")
else:
    print("fizetnie kell")
""",
    ),
    (
        "Az alkalmakat számként szoroztad. CSV-ből szöveg jön vissza, a szöveg kétszerese ismétlés.",
        """
import csv

berlet = {"nev": "$nev", "alkalom": $alkalom, "sportok": ["$s1", "$s2"], "fizetve": False, "lejar": None}
with open("berletek.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.DictWriter(f, fieldnames=list(berlet))
    iro.writeheader()
    iro.writerow(berlet)

with open("berletek.csv", encoding="utf-8", newline="") as f:
    vissza = list(csv.DictReader(f))[0]
print(int(vissza["alkalom"]) * 2)
print(len(vissza["sportok"]) == 2, vissza["lejar"] == "")
if vissza["fizetve"]:
    print("beengedjük")
else:
    print("fizetnie kell")
""",
    ),
    (
        "A sportokat listának vetted. A listát a kiírás egyetlen szöveggé alakította, zárójelekkel és aposztrófokkal együtt.",
        """
import csv

berlet = {"nev": "$nev", "alkalom": $alkalom, "sportok": ["$s1", "$s2"], "fizetve": False, "lejar": None}
with open("berletek.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.DictWriter(f, fieldnames=list(berlet))
    iro.writeheader()
    iro.writerow(berlet)

with open("berletek.csv", encoding="utf-8", newline="") as f:
    vissza = list(csv.DictReader(f))[0]
print(vissza["alkalom"] * 2)
print(True, vissza["lejar"] == "")
if vissza["fizetve"]:
    print("beengedjük")
else:
    print("fizetnie kell")
""",
    ),
]


def make(rng):
    s1, s2 = rng.sample(["úszás", "jóga", "fallabda", "tenisz", "torna"], 2)
    return {"nev": rng.choice(["Kiss Anna", "Bán Zoé", "Nagy Béla"]), "alkalom": rng.randint(5, 40), "s1": s1, "s2": s2}


def cases(rng, v):
    return [{}]
