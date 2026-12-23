TITLE = "Jelszószabályok"
CHAPTER = "P3"
OBJECTIVES = "P3.o3 P3.o4 P2.o4"

TASK = """
Egy belső rendszer regisztrációs oldala a jelszót három szabály szerint ellenőrzi. A program kérje be előbb a felhasználónevet, majd a jelszót, és ebben a sorrendben vizsgálja a szabályokat:

1. ha a jelszó **$least karakternél** rövidebb: `ELUTASÍTVA: túl rövid`;
2. ha a jelszóban szerepel a felhasználónév, akár más kis- és nagybetűkkel: `ELUTASÍTVA: benne van a név`;
3. ha a jelszó csupa számjegy: `ELUTASÍTVA: csak számjegy`.

Ha egyik sem igaz, a kimenet `ELFOGADVA`. Mindig csak az első megsértett szabályt írja ki.
"""
SOLUTION = """
nev = input("Felhasználónév: ")
jelszo = input("Jelszó: ")
if len(jelszo) < $least:
    print("ELUTASÍTVA: túl rövid")
elif nev.lower() in jelszo.lower():
    print("ELUTASÍTVA: benne van a név")
elif jelszo.isdecimal():
    print("ELUTASÍTVA: csak számjegy")
else:
    print("ELFOGADVA")
"""
WHY = """
Egyszerre legfeljebb egy üzenet kell, ezért `if`–`elif`–`else` lánc való ide, nem három külön `if`. Az `in` megkülönbözteti a kis- és nagybetűt; ha mindkét szöveget kisbetűssé teszed, a „Kati” és a „kati” ugyanannak számít. A jelszó maga nem változik meg, csak az összehasonlításhoz készül belőle kisbetűs másolat.
"""
MISTAKES = [
    (
        "A név keresése megkülönbözteti a kis- és nagybetűt, így egy nagybetűvel írt név átcsúszik.",
        """
nev = input()
jelszo = input()
if len(jelszo) < $least:
    print("ELUTASÍTVA: túl rövid")
elif nev in jelszo:
    print("ELUTASÍTVA: benne van a név")
elif jelszo.isdecimal():
    print("ELUTASÍTVA: csak számjegy")
else:
    print("ELFOGADVA")
""",
    ),
    (
        "Csak a jelszót alakítja kisbetűsre, ezért a nagybetűvel beírt felhasználónevet nem találja meg benne.",
        """
nev = input()
jelszo = input()
if len(jelszo) < $least:
    print("ELUTASÍTVA: túl rövid")
elif nev in jelszo.lower():
    print("ELUTASÍTVA: benne van a név")
elif jelszo.isdecimal():
    print("ELUTASÍTVA: csak számjegy")
else:
    print("ELFOGADVA")
""",
    ),
    (
        "A pontosan $least karakteres jelszó már elég hosszú: a „rövidebb” jele `<`.",
        """
nev = input()
jelszo = input()
if len(jelszo) <= $least:
    print("ELUTASÍTVA: túl rövid")
elif nev.lower() in jelszo.lower():
    print("ELUTASÍTVA: benne van a név")
elif jelszo.isdecimal():
    print("ELUTASÍTVA: csak számjegy")
else:
    print("ELFOGADVA")
""",
    ),
    (
        "Külön `if`-ek futnak, ezért egy jelszóra több üzenet is megjelenhet; csak az első kell.",
        """
nev = input()
jelszo = input()
if len(jelszo) < $least:
    print("ELUTASÍTVA: túl rövid")
if nev.lower() in jelszo.lower():
    print("ELUTASÍTVA: benne van a név")
if jelszo.isdecimal():
    print("ELUTASÍTVA: csak számjegy")
if len(jelszo) >= $least and nev.lower() not in jelszo.lower() and not jelszo.isdecimal():
    print("ELFOGADVA")
""",
    ),
]


def make(rng):
    return {"least": rng.choice([10, 12, 14])}


def cases(rng, v):
    n = v["least"]
    name = rng.choice(["admin", "teszt", "uzemelteto", "vendeg"])
    word = "".join(rng.choice("bcdfghjkmpqrstvwxz23456789") for _ in range(n))
    digits = "".join(rng.choice("0123456789") for _ in range(n + 3))
    return [
        {"stdin": f"{name}\n{word}-X7"},
        {"stdin": f"{name}\n{word}"},
        {"stdin": f"{name}\n{word[:-1]}"},
        {"stdin": f"{name}\n{name.upper()}-{word}"},
        {"stdin": f"{name.capitalize()}\n{word}-{name}"},
        {"stdin": f"{name}\n{digits}"},
        {"stdin": f"{name}\n123"},
    ]
