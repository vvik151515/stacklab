TITLE = "Mennyi hiányzik a kasszából?"
CHAPTER = "F1"
OBJECTIVES = "F1.o5"

TASK = """
Egy piaci pénztárgép az eladásokat a memóriájában gyűjti, és **$koteg** eladásonként írja ki őket egyszerre a kártyájára. A nap közepén lemerült. A papírszalagon minden eladás megvan, a kártyán viszont csak az, ami már kiíródott.

Írj egy `osszesites(eladasok, koteg)` függvényt. Az `eladasok` az összegek listája, időrendben. Az eredmény egy tuple két számmal: a kártyán lévő eladások összege, és az elveszett eladások összege.

A program végén írd ki az eredményt erre: `$eladasok`, **$koteg** eladásonkénti kiírással.
"""
SOLUTION = """
def osszesites(eladasok, koteg):
    kiirt = len(eladasok) // koteg * koteg
    return sum(eladasok[:kiirt]), sum(eladasok[kiirt:])


print(osszesites($eladasok, $koteg))
"""
WHY = """
Csak a teljes köteg jutott ki a kártyára. Hány eladás ez? Az egész osztás megmondja, hány köteg telt meg, a szorzás pedig, hogy ez hány eladás. Ami utána jön, a memóriában volt, és az árammal együtt elveszett.

A határeset árulkodó: ha az eladások száma pontosan osztható a köteg méretével, semmi nem veszett el. A köteg mérete alku: a nagyobb ritkábban ír, tehát gyorsabb, de egy áramszünetnél több vész el.
"""
MISTAKES = [
    (
        "Mindig elveszett az utolsó köteg, akkor is, ha éppen megtelt, és már kiíródott.",
        """
def osszesites(eladasok, koteg):
    kiirt = (len(eladasok) - 1) // koteg * koteg
    return sum(eladasok[:kiirt]), sum(eladasok[kiirt:])


print(osszesites($eladasok, $koteg))
""",
    ),
    (
        "Az első teljes köteg után mindent elveszettnek vettél, pedig a későbbi teljes kötegek is kiíródtak.",
        """
def osszesites(eladasok, koteg):
    return sum(eladasok[:koteg]), sum(eladasok[koteg:])


print(osszesites($eladasok, $koteg))
""",
    ),
    (
        "A két összeget fordított sorrendben adtad vissza.",
        """
def osszesites(eladasok, koteg):
    kiirt = len(eladasok) // koteg * koteg
    return sum(eladasok[kiirt:]), sum(eladasok[:kiirt])


print(osszesites($eladasok, $koteg))
""",
    ),
]


def make(rng):
    size = rng.randint(3, 5)
    count = size * 2 + rng.randint(1, size - 1)
    return {"koteg": size, "eladasok": [rng.randint(3, 60) * 100 for _ in range(count)]}


def cases(rng, v):
    n = rng.randint(1, 9) * 100
    groups = [
        (v["eladasok"], v["koteg"]),
        ([n, n + 100, n + 200, n + 300], 2),
        ([n, n + 100], 5),
        ([n, n + 50, n + 70], 1),
        ([], 3),
        ([n, 200, 300, 400, 500, 600, 700], 3),
    ]
    return [{"call": f"osszesites({sales}, {size})"} for sales, size in groups]
