TITLE = "Két rossz sor a kijelzőn"
CHAPTER = "E1a"
OBJECTIVES = "E1a.o2"
KIND = "debug"

TASK = """
Egy pályaudvar kijelzőjének programja a késéseket írja ki percben. Egy sor: vonat, menetrend szerinti indulás, tényleges indulás, pontosvesszővel. Két bejelentés jött: *„az óraváltáson átnyúló késés rossz”* és *„az éjfél után induló vonatnál negatív szám áll”*. Egy vonat legfeljebb 12 órát késhet, és korábban nem indul.

A helyes kimenetben a legnagyobb késésű vonat áll elöl, azonos késésnél ábécérendben, a pontos vonatok pedig kimaradnak. Keresd meg köztes értékekkel, hol tér el a program, és javítsd ki.
"""
STARTER = """
def perc(ido):
    ora, p = ido.split(":")
    return int(ora) * 100 + int(p)


def keses(sor):
    vonat, terv, teny = sor.split(";")
    return vonat, perc(teny) - perc(terv)


def tabla(sorok):
    parok = [keses(sor) for sor in sorok]
    kesok = [par for par in parok if par[1] != 0]
    return sorted(kesok, key=lambda par: (-par[1], par[0]))


print(tabla($sorok))
"""
SOLUTION = """
def perc(ido):
    ora, p = ido.split(":")
    return int(ora) * 60 + int(p)


def keses(sor):
    vonat, terv, teny = sor.split(";")
    kesik = perc(teny) - perc(terv)
    if kesik < 0:
        kesik += 24 * 60
    return vonat, kesik


def tabla(sorok):
    parok = [keses(sor) for sor in sorok]
    kesok = [par for par in parok if par[1] > 0]
    return sorted(kesok, key=lambda par: (-par[1], par[0]))


print(tabla($sorok))
"""
WHY = """
A két tünet két külön ok. Az első a `perc` függvényben van: egy óra 60 perc, nem 100. Azonos órán belül ez nem látszik, mert az óra kiesik a különbségből.

A második a `keses` függvényben: éjfél után a tényleges idő kisebb szám, mint a tervezett. Ha a késés legfeljebb 12 óra lehet, a negatív különbség csak ezt jelentheti, és egy teljes napot kell hozzáadni.
"""
MISTAKES = [
    (
        "Csak az óraváltást javította, az éjfél utáni vonat késése negatív marad, és ezért kimarad a táblából.",
        """
def perc(ido):
    ora, p = ido.split(":")
    return int(ora) * 60 + int(p)


def keses(sor):
    vonat, terv, teny = sor.split(";")
    kesik = perc(teny) - perc(terv)
    return vonat, kesik


def tabla(sorok):
    parok = [keses(sor) for sor in sorok]
    kesok = [par for par in parok if par[1] > 0]
    return sorted(kesok, key=lambda par: (-par[1], par[0]))


print(tabla($sorok))
""",
    ),
    (
        "Csak az éjfélt javította, egy óra továbbra is 100 perc.",
        """
def perc(ido):
    ora, p = ido.split(":")
    return int(ora) * 100 + int(p)


def keses(sor):
    vonat, terv, teny = sor.split(";")
    kesik = perc(teny) - perc(terv)
    if kesik < 0:
        kesik += 24 * 60
    return vonat, kesik


def tabla(sorok):
    parok = [keses(sor) for sor in sorok]
    kesok = [par for par in parok if par[1] > 0]
    return sorted(kesok, key=lambda par: (-par[1], par[0]))


print(tabla($sorok))
""",
    ),
    (
        "A negatív késés előjelét fordította meg ahelyett, hogy egy napot adott volna hozzá.",
        """
def perc(ido):
    ora, p = ido.split(":")
    return int(ora) * 60 + int(p)


def keses(sor):
    vonat, terv, teny = sor.split(";")
    kesik = perc(teny) - perc(terv)
    if kesik < 0:
        kesik = -kesik
    return vonat, kesik


def tabla(sorok):
    parok = [keses(sor) for sor in sorok]
    kesok = [par for par in parok if par[1] > 0]
    return sorted(kesok, key=lambda par: (-par[1], par[0]))


print(tabla($sorok))
""",
    ),
]


def make(rng):
    names = rng.sample(["Tisza", "Mátra", "Alföld", "Hernád", "Balaton", "Bakony"], 4)
    h, m = rng.randint(7, 19), rng.randint(40, 57)
    late, night = rng.randint(8, 30), rng.randint(5, 40)

    def clock(minutes):
        return f"{minutes // 60 % 24}:{minutes % 60:02}"

    a, n = h * 60 + m, 23 * 60 + rng.randint(45, 58)
    rows = [
        f"{names[0]};{clock(a)};{clock(a + 60 - m + late)}",
        f"{names[1]};{clock(n)};{clock(n + 15 + night)}",
        f"{names[2]};{h}:10;{h}:10",
        f"{names[3]};{h}:05;{h}:{rng.randint(10, 20)}",
    ]
    rng.shuffle(rows)
    return {"sorok": rows}


def cases(rng, v):
    return [
        {"call": f"tabla({v['sorok']!r})"},
        {"call": "tabla(['A;8:50;9:10', 'B;8:00;8:20', 'C;9:00;9:00'])"},
        {"call": "tabla(['Z;23:59;0:01', 'A;0:00;0:02'])"},
        {"call": "tabla(['X;18:00;6:00'])"},
        {"call": "tabla(['X;0:05;0:05'])"},
        {"call": "tabla([])"},
    ]
