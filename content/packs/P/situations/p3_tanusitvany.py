TITLE = "Tanúsítványok lejárata"
CHAPTER = "P3"
OBJECTIVES = "P3.o2 P3.o5"

TASK = """
Egy weboldal titkosított kapcsolatához érvényes tanúsítvány kell. Ha lejár, a böngészők figyelmeztetéssel fogadják a látogatót, ezért a lejárat előtt időben szólni kell.

A program kérje be, hány nap van hátra a lejáratig (egész szám, negatív is lehet), és írjon ki egyetlen szót:

- `LEJÁRT`, ha a szám negatív;
- `SÜRGŐS`, ha legfeljebb **$urgent** nap van hátra (0 nap: ma jár le, de még érvényes);
- `HAMAROSAN`, ha ennél több, de legfeljebb **$soon** nap;
- `RENDBEN` minden más esetben.
"""
SOLUTION = """
nap = int(input("Hátralévő napok: "))
if nap < 0:
    print("LEJÁRT")
elif nap <= $urgent:
    print("SÜRGŐS")
elif nap <= $soon:
    print("HAMAROSAN")
else:
    print("RENDBEN")
"""
WHY = """
Az ágakat a legszigorúbb feltételtől a legengedékenyebb felé kell sorba tenni, mert az első igaz ág fut le. A „legfeljebb” a határt is magába foglalja, ezért `<=`. A programot a határokon érdemes kipróbálni: -1, 0, $urgent, $urgent + 1, $soon és $soon + 1.
"""
MISTAKES = [
    (
        "A határérték kimaradt: a „legfeljebb” a megadott napot is tartalmazza, oda `<=` kell.",
        """
nap = int(input())
if nap < 0:
    print("LEJÁRT")
elif nap < $urgent:
    print("SÜRGŐS")
elif nap < $soon:
    print("HAMAROSAN")
else:
    print("RENDBEN")
""",
    ),
    (
        "Az ágak sorrendje rossz: a tágabb feltétel előbb igaz, ezért a `SÜRGŐS` sosem jelenik meg.",
        """
nap = int(input())
if nap < 0:
    print("LEJÁRT")
elif nap <= $soon:
    print("HAMAROSAN")
elif nap <= $urgent:
    print("SÜRGŐS")
else:
    print("RENDBEN")
""",
    ),
    (
        "A 0 nap még nem lejárt: a tanúsítvány aznap érvényes.",
        """
nap = int(input())
if nap <= 0:
    print("LEJÁRT")
elif nap <= $urgent:
    print("SÜRGŐS")
elif nap <= $soon:
    print("HAMAROSAN")
else:
    print("RENDBEN")
""",
    ),
]


def make(rng):
    return {"urgent": rng.choice([5, 7, 10, 14]), "soon": rng.choice([21, 28, 30, 45])}


def cases(rng, v):
    days = [rng.randint(v["urgent"] + 2, v["soon"] - 2), -1, 0, v["urgent"], v["urgent"] + 1, v["soon"], v["soon"] + 1]
    return [{"stdin": str(d)} for d in [*days, rng.randint(60, 300)]]
