TITLE = "Felhőszámla magyar számformátummal"
CHAPTER = "P2"
OBJECTIVES = "P2.o1 P2.o2 P2.o5"

TASK = """
Egy bérelt virtuális gép óradíja a szolgáltató magyar nyelvű árlistáján **tizedesvesszővel** szerepel, például `$example`. A program kérje be sorban:

1. az óradíjat euróban, ahogyan az árlistán áll;
2. a havi üzemórák számát, egész számként.

Írja ki a havi díjat két tizedesjeggyel, az ezreseket vesszővel tagolva.
"""
SOLUTION = """
oradij = float(input("Óradíj: ").replace(",", "."))
orak = int(input("Üzemórák: "))
print(f"Havi díj: {oradij * orak:,.2f} euró")
"""
WHY = """
A `float()` csak tizedespontot fogad el, ezért a vesszőt az átalakítás előtt kell pontra cserélni. A kiírás formátuma `,.2f`: a vessző az ezreseket tagolja, a `.2f` két tizedesjegyre kerekít. A kerekítés csak a kiírást érinti, a szorzás a teljes pontossággal történik.
"""
MISTAKES = [
    (
        "A vessző törlése nem átváltás: a „0,42” így 42 lesz, az összeg pedig a százszorosa.",
        """
oradij = float(input().replace(",", ""))
orak = int(input())
print(f"Havi díj: {oradij * orak:,.2f} euró")
""",
    ),
    (
        "Az összeg jó, de az ezresek tagolása hiányzik a formátumból.",
        """
oradij = float(input().replace(",", "."))
orak = int(input())
print(f"Havi díj: {oradij * orak:.2f} euró")
""",
    ),
    (
        "Az óradíj a szorzás előtt lett kerekítve, ezért az összeg elcsúszik.",
        """
oradij = round(float(input().replace(",", ".")), 1)
orak = int(input())
print(f"Havi díj: {oradij * orak:,.2f} euró")
""",
    ),
]


def make(rng):
    return {"example": f"{rng.randint(2, 4)},{rng.choice([15, 25, 35, 45, 65, 85])}"}


def cases(rng, v):
    def one(price):
        return {"stdin": f"{price}\n{rng.randint(600, 744)}"}

    return [
        one(v["example"]),
        one(f"0,{rng.choice([12, 24, 37, 48])}"),
        one(f"{rng.randint(4, 12)},{rng.choice([15, 45, 75])}"),
        one(f"{rng.randint(2, 9)},5"),
        one(f"0,0{rng.randint(1, 4)}"),
    ]
