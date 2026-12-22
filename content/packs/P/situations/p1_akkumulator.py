TITLE = "Meddig bírja az akkumulátor?"
CHAPTER = "P1"
OBJECTIVES = "P1.o2 P1.o3 P1.o4"

TASK = """
Áramszünetkor a szervereket egy szünetmentes tápegység akkumulátora látja el. Az akkumulátor **$wh wattóra** energiát tárol, de ennek csak a **$eff%-a** jut el a gépekhez, a többi hővé alakul. A gépek együtt **$load watt** teljesítményt vesznek fel.

Egy wattóra egy watt teljesítményt egy órán át fedez. Számold ki, meddig bírja az akkumulátor, és írd ki órában és percben, a megkezdett percet már nem számítva. A program más adatokkal is működjön.
"""
STARTER = """
energia = $wh
hatasfok = $eff
terheles = $load

"""
SOLUTION = """
energia = $wh
hatasfok = $eff
terheles = $load

percek = energia * hatasfok * 60 // (100 * terheles)
print("Üzemidő:", percek // 60, "óra", percek % 60, "perc")
"""
WHY = """
A hasznos energia `energia * hatasfok / 100` wattóra, ezt osztja el a terhelés órákra, a 60-szoros szorzó pedig percre vált. A példa egyetlen egészosztással számol, ezért a megkezdett perc magától elmarad. A nevező zárójelben van: nélküle a Python balról jobbra haladna, és a terheléssel szorozna, nem osztana.

A percekből az óra `// 60`, a maradék perc `% 60`. Kisebb lépésekre bontva is jó, ha a kerekítés csak a végén történik.
"""
MISTAKES = [
    (
        "A nevezőből hiányzik a zárójel, ezért a program a terheléssel szoroz, nem oszt.",
        """
energia = $wh
hatasfok = $eff
terheles = $load
percek = energia * hatasfok * 60 // 100 * terheles
print("Üzemidő:", percek // 60, "óra", percek % 60, "perc")
""",
    ),
    (
        "A veszteség kimaradt: a tárolt energia nem jut el teljesen a gépekhez.",
        """
energia = $wh
hatasfok = $eff
terheles = $load
percek = energia * 60 // terheles
print("Üzemidő:", percek // 60, "óra", percek % 60, "perc")
""",
    ),
    (
        "Az órák jók, de a percek helyén az összes perc áll: a teljes órákat le kell választani róla (`% 60`).",
        """
energia = $wh
hatasfok = $eff
terheles = $load
percek = energia * hatasfok * 60 // (100 * terheles)
print("Üzemidő:", percek // 60, "óra", percek, "perc")
""",
    ),
]


def make(rng):
    return {"wh": rng.randrange(1500, 6001, 250), "eff": rng.randint(84, 95), "load": rng.randrange(320, 901, 20)}


def cases(rng, v):
    return [{}] + [
        {
            "values": {
                "energia": rng.randrange(800, 9001, 50),
                "hatasfok": rng.randint(80, 97),
                "terheles": rng.randrange(150, 760, 10),
            }
        }
        for _ in range(4)
    ]
