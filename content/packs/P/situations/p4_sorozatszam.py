TITLE = "Elgépelt sorozatszámok kiszűrése"
CHAPTER = "P4"
OBJECTIVES = "P4.o3 P4.o4 P2.o1"

TASK = """
Egy gyártó sorozatszámaiban az utolsó számjegy ellenőrző szám: a többi számjegy összegének utolsó jegye. Így egy elgépelt jegy azonnal kiderül. A `$example` például helyes.

A sorozatszámban kötőjelek is vannak, ezek csak az olvasást segítik, a számításban nem szerepelnek. Az utolsó karakter mindig az ellenőrző szám.

A program kérjen be egy sorozatszámot, írja ki, milyen ellenőrző számnak kellene a végén állnia, majd azt, hogy `HELYES` vagy `HIBÁS`.
"""
SOLUTION = """
szam = input("Sorozatszám: ").strip()
osszeg = 0
for jegy in szam[:-1]:
    if jegy == "-":
        continue
    osszeg += int(jegy)
vart = osszeg % 10
print(f"Várt ellenőrző szám: {vart}")
if int(szam[-1]) == vart:
    print("HELYES")
else:
    print("HIBÁS")
"""
WHY = """
A ciklus a szöveg karakterein megy végig, az utolsó nélkül (`[:-1]`). A kötőjelet a `continue` átugorja, mert az `int("-")` hibát adna. Egy szám utolsó jegye a 10-zel való osztás maradéka.

Az összehasonlításnál mindkét oldal szám: az `szam[-1]` szöveg, ezért előbb `int()` kell. A `"7" == 7` mindig hamis lenne.
"""
MISTAKES = [
    (
        "Az ellenőrző szám is belekerült az összegbe: csak a többi számjegyet kell összeadni.",
        """
szam = input().strip()
osszeg = 0
for jegy in szam:
    if jegy == "-":
        continue
    osszeg += int(jegy)
vart = osszeg % 10
print(f"Várt ellenőrző szám: {vart}")
if int(szam[-1]) == vart:
    print("HELYES")
else:
    print("HIBÁS")
""",
    ),
    (
        "A várt szám jó, de szöveget hasonlítasz számhoz, és az sosem egyenlő: az utolsó karaktert előbb alakítsd számmá.",
        """
szam = input().strip()
osszeg = 0
for jegy in szam[:-1]:
    if jegy == "-":
        continue
    osszeg += int(jegy)
vart = osszeg % 10
print(f"Várt ellenőrző szám: {vart}")
if szam[-1] == vart:
    print("HELYES")
else:
    print("HIBÁS")
""",
    ),
    (
        "A `break` az első kötőjelnél kilép a ciklusból; a kötőjelet csak át kell ugrani (`continue`).",
        """
szam = input().strip()
osszeg = 0
for jegy in szam[:-1]:
    if jegy == "-":
        break
    osszeg += int(jegy)
vart = osszeg % 10
print(f"Várt ellenőrző szám: {vart}")
if int(szam[-1]) == vart:
    print("HELYES")
else:
    print("HIBÁS")
""",
    ),
]


def _serial(rng, off=0):
    digits = [rng.randint(1, 9) for _ in range(8)]
    end = (sum(digits) + off) % 10
    text = "".join(str(d) for d in digits)
    return f"{text[:4]}-{text[4:]}-{end}"


def make(rng):
    return {"example": _serial(rng)}


def cases(rng, v):
    return [
        {"stdin": v["example"]},
        {"stdin": _serial(rng, off=rng.randint(1, 9))},
        {"stdin": _serial(rng)},
        {"stdin": _serial(rng, off=5) + " "},
        {"stdin": "1-" + str(rng.choice([1, 2]))},
    ]
