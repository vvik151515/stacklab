TITLE = "Mit nem ehet meg Dóri?"
CHAPTER = "F2"
OBJECTIVES = "F2.o4"
KIND = "read"

TASK = """
Egy cukrászda minden süteményhez egyetlen számban tárolja, mi van benne. Ugyanígy van felírva, Dóri mire érzékeny. A program egy rendelést néz át.

Olvasd el, és írd le, mit ír ki. Ne futtasd. Írd fel a három számot kettes alakban egymás alá, és oszloponként haladj.
"""
SOLUTION = """
GLUTEN = 1
TEJ = 2
TOJAS = 4
DIO = 8

torta = $torta
fagylalt = $fagylalt
dori = $dori

print(torta & fagylalt)
print(torta | fagylalt)
print(dori & ~fagylalt)
if torta & dori:
    print("torta: nem")
else:
    print("torta: igen")
if fagylalt & DIO and dori & DIO:
    print("diós, vigyázz")
else:
    print("dió miatt jó")
"""
WHY = """
Az első sor a **közös** összetevőket adja, a második mindent, ami legalább az egyikben benne van. Nem összeadás: ami mindkettőben szerepel, azt az összeadás kétszer számolná, a `|` egyszer.

A harmadik sor kivonja Dóri listájából azt, ami a fagylaltban megvan: marad, amire érzékeny, de a fagylaltban nincs benne. Az `if torta & dori` akkor igaz, ha akár egyetlen közös bit is van. Az utolsó feltétel két külön kérdés ugyanarról a bitről, közöttük a szokásos `and`.
"""
MISTAKES = [
    (
        "A második sorban összeadtad a két számot. Ami mindkettőben benne van, az a `|` műveletnél csak egyszer számít.",
        """
torta, fagylalt, dori = $torta, $fagylalt, $dori
print(torta & fagylalt)
print(torta + fagylalt)
print(dori & ~fagylalt)
print("torta: nem" if torta & dori else "torta: igen")
print("diós, vigyázz" if fagylalt & 8 and dori & 8 else "dió miatt jó")
""",
    ),
    (
        "Felcserélted a két műveletet: az `&` a közös biteket adja, a `|` az összeset.",
        """
torta, fagylalt, dori = $torta, $fagylalt, $dori
print(torta | fagylalt)
print(torta & fagylalt)
print(dori & ~fagylalt)
print("torta: nem" if torta & dori else "torta: igen")
print("diós, vigyázz" if fagylalt & 8 and dori & 8 else "dió miatt jó")
""",
    ),
    (
        "A harmadik sorban a megfordítás kimaradt: a `~` miatt azok a bitek maradnak, amelyek a fagylaltban **nincsenek** benne.",
        """
torta, fagylalt, dori = $torta, $fagylalt, $dori
print(torta & fagylalt)
print(torta | fagylalt)
print(dori & fagylalt)
print("torta: nem" if torta & dori else "torta: igen")
print("diós, vigyázz" if fagylalt & 8 and dori & 8 else "dió miatt jó")
""",
    ),
]


def make(rng):
    while True:
        cake, ice, dora = rng.randint(3, 14), rng.randint(3, 14), rng.randint(1, 14)
        if cake & ice and cake != ice and dora & ~ice != dora & ice:
            return {"torta": cake, "fagylalt": ice, "dori": dora}


def cases(rng, v):
    return [{}]
