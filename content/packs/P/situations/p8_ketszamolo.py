TITLE = "Két számoló, egy új adat"
CHAPTER = "P8"
OBJECTIVES = "P8.o7"
KIND = "read"

TASK = """
Két függvény ugyanazt számolja: egy kávézó napi fogyasztását italonként. Eddig mindig egyformán számoltak. Ma viszont olyan ital is volt, amelyet azelőtt nem árultak. Írd le pontosan, mit ír ki a program.
"""
SOLUTION = """
def elso(sorok):
    kave = 0
    tea = 0
    for sor in sorok:
        ital, darab = sor.split(";")
        if ital == "kávé":
            kave += int(darab)
        elif ital == "tea":
            tea += int(darab)
    return {"kávé": kave, "tea": tea}


def masodik(sorok):
    fogyott = {}
    for sor in sorok:
        ital, darab = sor.split(";")
        fogyott[ital] = fogyott.get(ital, 0) + int(darab)
    return fogyott


tegnap = ["kávé;$a", "tea;$b", "kávé;$c"]
ma = ["tea;$b", "$uj;$d", "tea;$c"]
for nap in [tegnap, ma]:
    x = elso(nap)
    y = masodik(nap)
    print(sum(x.values()), sum(y.values()), x == y)
print("kávé" in elso(ma), "kávé" in masodik(ma))
"""
WHY = """
- A tegnapi adatnál mindkettő ugyanazt adja, ezért ebből a napból nem derül ki, hogy különböznek.
- Ma az első függvény az új italt egyik ágban sem találja, és szó nélkül kihagyja. Az összege kisebb, mint a másodiké, és semmi nem jelzi.
- A második bármilyen italnak számlálót nyit. Cserébe az, amiből ma nem fogyott, nem szerepel nála, az elsőnél viszont 0 értékkel ott van. Ez is különbség: ha a jelentésben a nulla is kell, a másodikat ki kell egészíteni.
"""
MISTAKES = [
    (
        "Az új ital az első függvényben is beleszámított az összegbe. Ott viszont csak két ág van, és egyik sem illik rá.",
        """
def szamol(sorok):
    fogyott = {"kávé": 0, "tea": 0}
    for sor in sorok:
        ital, darab = sor.split(";")
        fogyott[ital] = fogyott.get(ital, 0) + int(darab)
    return fogyott


tegnap = ["kávé;$a", "tea;$b", "kávé;$c"]
ma = ["tea;$b", "$uj;$d", "tea;$c"]
print(sum(szamol(tegnap).values()), sum(szamol(tegnap).values()), True)
print(sum(szamol(ma).values()), sum(szamol(ma).values()), False)
print(True, False)
""",
    ),
    (
        "Az utolsó sorban felcserélted a kettőt. Az első függvény a kávé kulcsát akkor is beleteszi, ha nem fogyott belőle.",
        """
print($a + $b + $c, $a + $b + $c, True)
print($b + $c, $b + $c + $d, False)
print(False, True)
""",
    ),
    (
        "A tegnapi napnál is különbséget írtál. A két függvény eredménye ott elemről elemre egyforma, ezért az összehasonlítás igaz.",
        """
print($a + $b + $c, $a + $b + $c, False)
print($b + $c, $b + $c + $d, False)
print(True, False)
""",
    ),
]


def make(rng):
    return {
        "a": rng.randint(3, 9),
        "b": rng.randint(10, 19),
        "c": rng.randint(20, 29),
        "d": rng.randint(4, 9),
        "uj": rng.choice(["kakaó", "limonádé", "málnaszörp"]),
    }


def cases(rng, v):
    return [{}]
