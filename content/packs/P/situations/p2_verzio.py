TITLE = "A következő kiadás száma"
CHAPTER = "P2"
OBJECTIVES = "P2.o1 P2.o3 P2.o4"

TASK = """
Egy program kiadásait három számmal jelölik, például `v$example`. Az első a fő verzió, a második az alverzió, a harmadik a javítás sorszáma. Új funkció kiadásakor az alverzió eggyel nő, a javítás sorszáma pedig nulláról indul újra.

A program kérje be a mostani verziót, és írja ki a fő verziót, majd a következő, új funkciót tartalmazó kiadás jelét. Bármelyik szám lehet több jegyű.
"""
SOLUTION = """
verzio = input("Mostani verzió: ").strip()
elso = verzio.find(".")
utolso = verzio.rfind(".")
fo = verzio[1:elso]
al = int(verzio[elso + 1:utolso])
print(f"Fő verzió: {fo}")
print(f"Következő kiadás: v{fo}.{al + 1}.0")
"""
WHY = """
A számok hossza változhat, ezért a pontok helyét meg kell keresni: `find` az elsőt adja, `rfind` az utolsót. A kettő közötti szelet még szöveg, hozzáadni csak az `int()` után lehet. A fő verzióval nem számolunk, az maradhat szöveg.
"""
MISTAKES = [
    (
        "Az alverzió szövegként maradt, ezért a `+` hozzáírta az 1-est, nem hozzáadta.",
        """
verzio = input().strip()
elso = verzio.find(".")
utolso = verzio.rfind(".")
fo = verzio[1:elso]
al = verzio[elso + 1:utolso]
print(f"Fő verzió: {fo}")
print(f"Következő kiadás: v{fo}.{al + '1'}.0")
""",
    ),
    (
        "A javítás sorszáma nem indul újra nulláról.",
        """
verzio = input().strip()
elso = verzio.find(".")
utolso = verzio.rfind(".")
fo = verzio[1:elso]
al = int(verzio[elso + 1:utolso])
print(f"Fő verzió: {fo}")
print(f"Következő kiadás: v{fo}.{al + 1}{verzio[utolso:]}")
""",
    ),
    (
        "A helyek be vannak írva a programba, ezért csak egyjegyű számokkal működik.",
        """
verzio = input().strip()
fo = verzio[1:2]
al = int(verzio[3:4])
print(f"Fő verzió: {fo}")
print(f"Következő kiadás: v{fo}.{al + 1}.0")
""",
    ),
]


def make(rng):
    return {"example": f"{rng.randint(1, 9)}.{rng.randint(10, 48)}.{rng.randint(1, 9)}"}


def cases(rng, v):
    return [
        {"stdin": "v" + v["example"]},
        {"stdin": f"v{rng.randint(1, 9)}.9.{rng.randint(1, 30)}"},
        {"stdin": f"v{rng.randint(10, 30)}.{rng.randint(0, 8)}.{rng.randint(10, 99)}"},
        {"stdin": f" v{rng.randint(1, 9)}.{rng.randint(100, 250)}.{rng.randint(1, 9)} "},
        {"stdin": f"v0.{rng.randint(1, 8)}.0"},
    ]
