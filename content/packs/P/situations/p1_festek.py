TITLE = "A festékszámoló, amely nem indul el"
CHAPTER = "P1"
KIND = "debug"
OBJECTIVES = "P1.o5 P1.o2"

TASK = """
Egy festékbolt programja kiszámolná, mennyi festék kell egy falra. A gépelés közben több hiba is belekerült: most el sem indul.

- A fal **$width méter** széles és **$height méter** magas, és **$coats réteget** kap.
- Egy liter festék **$cover négyzetméterre** elég, egy rétegben.

Javítsd ki a programot, hibaüzenetről hibaüzenetre haladva. Két sort írjon ki: a fal területét, és hány liter kell, egy tizedesre kerekítve. A kiírt szövegek és a négy adat neve maradjon. Más fallal is működjön.
"""
STARTER = """
szelesseg = $width
magassag = $height
retegek = "$coats"
kiadossag = $cover

terulet = szelesseg * magassag
print("Terület:", terulet, "m2"
liter = teruelt * retegek / kiadossag
print("Festék:", round(liter, 1), "liter")
"""
SOLUTION = """
szelesseg = $width
magassag = $height
retegek = $coats
kiadossag = $cover

terulet = szelesseg * magassag
print("Terület:", terulet, "m2")
liter = terulet * retegek / kiadossag
print("Festék:", round(liter, 1), "liter")
"""
WHY = """
Három hiba volt, és mindegyik máskor derül ki.

- A hiányzó zárójel **szintaktikai hiba**: a program el sem indul, a terület sem jelenik meg.
- Az elírt `teruelt` név **futás közben** ad `NameError`-t. A terület sora addigra már kiíródott.
- A rétegek száma idézőjelben állt, tehát szöveg volt. A `terulet * retegek` egy egész számmal szorozza a szöveget: ez szabályos, csak ismétlést jelent. A hiba egy lépéssel később, az osztásnál jön elő `TypeError` alakjában, pedig az oka a harmadik sorban van.

Ha egy hibaüzenet olyan sorra mutat, amely jónak látszik, nézd meg, honnan kapták az értéküket a benne szereplő nevek.
"""
MISTAKES = [
    (
        "A hibaüzenetek eltűntek, de a rétegek száma kimaradt a számításból.",
        """
szelesseg = $width
magassag = $height
retegek = $coats
kiadossag = $cover
terulet = szelesseg * magassag
print("Terület:", terulet, "m2")
liter = terulet / kiadossag
print("Festék:", round(liter, 1), "liter")
""",
    ),
    (
        "A rétegek számát beírtad a képletbe. Ha a `retegek` értéke megváltozik, a program nem veszi észre.",
        """
szelesseg = $width
magassag = $height
retegek = "$coats"
kiadossag = $cover
terulet = szelesseg * magassag
print("Terület:", terulet, "m2")
liter = terulet * $coats / kiadossag
print("Festék:", round(liter, 1), "liter")
""",
    ),
    (
        "A kiadósság azt mondja meg, egy liter hány négyzetméterre elég, tehát osztani kell vele, nem szorozni.",
        """
szelesseg = $width
magassag = $height
retegek = $coats
kiadossag = $cover
terulet = szelesseg * magassag
print("Terület:", terulet, "m2")
liter = terulet * retegek * kiadossag
print("Festék:", round(liter, 1), "liter")
""",
    ),
]


def make(rng):
    return {
        "width": rng.randint(4, 12),
        "height": rng.randint(2, 4),
        "coats": rng.randint(2, 3),
        "cover": rng.randint(7, 12),
    }


def cases(rng, v):
    return [{}] + [
        {
            "values": {
                "szelesseg": rng.randint(3, 20),
                "magassag": rng.randint(2, 5),
                "retegek": rng.choice([1, 4, 5]),
                "kiadossag": rng.randint(6, 14),
            }
        }
        for _ in range(4)
    ]
