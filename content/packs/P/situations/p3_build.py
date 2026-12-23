TITLE = "Melyik kiadás az újabb?"
CHAPTER = "P3"
OBJECTIVES = "P3.o1 P3.o2"
KIND = "debug"

TASK = """
Egy frissítőprogram két sorszámot kap: melyik kiadás van a gépre telepítve, és melyik érhető el a szerveren. Ebből dönti el, mi a teendő:

- ha a szerveren nagyobb sorszámú kiadás van: `FRISSÍTÉS`;
- ha a kettő azonos: `NAPRAKÉSZ`;
- ha a telepített a nagyobb: `ELLENŐRIZD` (valaki kézzel tehetett fel újabbat).

Hónapokig jól működött. Amióta a szerveren a **$new. kiadás** van, a **$old. kiadást** futtató gépek nem frissülnek, hanem ellenőrzést kérnek. A `0$old` alakban beírt sorszámot sem tartja azonosnak a $old-gyel. Javítsd ki a programot.
"""
STARTER = """
telepitett = input("Telepített kiadás: ").strip()
elerheto = input("Elérhető kiadás: ").strip()
if telepitett < elerheto:
    print("FRISSÍTÉS")
elif telepitett == elerheto:
    print("NAPRAKÉSZ")
else:
    print("ELLENŐRIZD")
"""
SOLUTION = """
telepitett = int(input("Telepített kiadás: "))
elerheto = int(input("Elérhető kiadás: "))
if telepitett < elerheto:
    print("FRISSÍTÉS")
elif telepitett == elerheto:
    print("NAPRAKÉSZ")
else:
    print("ELLENŐRIZD")
"""
WHY = """
Az ágak és a jelek jók, az adat típusa nem. Az `input` szöveget ad, és két szöveget a Python karakterenként hasonlít össze: a `"$old"` első karaktere nagyobb, mint a `"$new"` első karaktere, ezért a $old számít a nagyobbnak. Azonos hosszú sorszámoknál a szöveg és a szám sorrendje megegyezik, ezért nem tűnt fel a hiba, amíg a kiadások száma egy számjeggyel hosszabb nem lett.

**Miről ismered fel?** Ha egy program addig jó, amíg a számok ugyanannyi jegyűek, szinte biztos, hogy szövegként tárolt számokat hasonlít össze. A javítás a beolvasásnál van, nem a feltételben.
"""
MISTAKES = [
    (
        "A feltétel megfordítása a $new. kiadásnál jónak látszik, de az egyforma hosszú sorszámoknál éppen a rossz választ adja. A baj nem a jel, hanem az, hogy két szöveget hasonlítasz össze.",
        """
telepitett = input().strip()
elerheto = input().strip()
if telepitett > elerheto:
    print("FRISSÍTÉS")
elif telepitett == elerheto:
    print("NAPRAKÉSZ")
else:
    print("ELLENŐRIZD")
""",
    ),
    (
        "Az egyik sorszám szám lett, a másik szöveg maradt, vagy csak a `<` előtt alakítod át őket. A `==` is két számot hasonlítson össze, különben a `0$old` és a `$old` különbözik.",
        """
telepitett = input().strip()
elerheto = input().strip()
if int(telepitett) < int(elerheto):
    print("FRISSÍTÉS")
elif telepitett == elerheto:
    print("NAPRAKÉSZ")
else:
    print("ELLENŐRIZD")
""",
    ),
    (
        "A sorszámok hossza nem dönt: a `0$old` hosszabb, mint a `$old`, mégis ugyanaz a kiadás.",
        """
telepitett = input().strip()
elerheto = input().strip()
if len(telepitett) < len(elerheto) or telepitett < elerheto and len(telepitett) == len(elerheto):
    print("FRISSÍTÉS")
elif telepitett == elerheto:
    print("NAPRAKÉSZ")
else:
    print("ELLENŐRIZD")
""",
    ),
]


def make(rng):
    return {"old": rng.randint(71, 99), "new": rng.randint(100, 119)}


def cases(rng, v):
    old, new = v["old"], v["new"]
    pairs = [(old, new), (new, old), (old, old), (f"0{old}", old), (old - 1, old), (old, old - 1), (new, new + 2)]
    return [{"stdin": f"{a}\n{b}\n"} for a, b in pairs]
