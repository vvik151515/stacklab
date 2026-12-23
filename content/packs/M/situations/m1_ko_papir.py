TITLE = "Mit mutat legközelebb?"
CHAPTER = "M1"
OBJECTIVES = "M1.o2"

TASK = """
Egy barátod kő-papír-ollóban mindig ugyanabba a szokásba esik: amit az előbb mutatott, az sokat elárul arról, mi jön. Az eddigi mutatásai sorrendben: `$lepesek`

Írj egy `tipp(lepesek)` függvényt, amely az **utolsó** mutatása alapján megmondja, mi szokott utána jönni, és hány esetből hányszor: `("papír", 2, 3)` azt jelenti, hogy három esetből kétszer papír jött. Egyenlőségnél az nyer, amelyik előbb fordult elő ezen az előzményen. Ha az utolsó mutatás után eddig még semmi sem következett, az eredmény `None`.

A program végén írd ki a függvény eredményét erre a listára.
"""
SOLUTION = """
def tipp(lepesek):
    utana = {}
    for elozo, kovetkezo in zip(lepesek, lepesek[1:]):
        if elozo == lepesek[-1]:
            utana[kovetkezo] = utana.get(kovetkezo, 0) + 1
    if not utana:
        return None
    legjobb = max(utana, key=lambda mit: utana[mit])
    return legjobb, utana[legjobb], sum(utana.values())


print(tipp($lepesek))
"""
WHY = """
Ugyanaz a párszámlálás, mint a szavaknál, csak egyetlen „szó”, az utolsó mutatás folytatásaira van szükség. Ezért nem kell a teljes modell: elég egy szótár.

Az utolsó mutatás a listában folytatás nélkül áll, ezért nem számít bele az esetek számába. A `zip` ezt magától kihagyja.

A darabszám azért fontos a tipp mellett, mert a „100%” egyetlen esetből is kijön. Kétszer három esetből már valamivel többet mond, de egy szokást bizonyítani ez is kevés.
"""
MISTAKES = [
    (
        "Az összes mutatásból a leggyakoribbat adja, nem azt, ami az utolsó után szokott jönni.",
        """
def tipp(lepesek):
    db = {}
    for mit in lepesek:
        db[mit] = db.get(mit, 0) + 1
    legjobb = max(db, key=lambda mit: db[mit])
    return legjobb, db[legjobb], len(lepesek)

print(tipp($lepesek))
""",
    ),
    (
        "Az esetek számába az utolsó, még folytatás nélküli mutatást is beleszámolja.",
        """
def tipp(lepesek):
    utana = {}
    for elozo, kovetkezo in zip(lepesek, lepesek[1:]):
        if elozo == lepesek[-1]:
            utana[kovetkezo] = utana.get(kovetkezo, 0) + 1
    if not utana:
        return None
    legjobb = max(utana, key=lambda mit: utana[mit])
    return legjobb, utana[legjobb], lepesek.count(lepesek[-1])

print(tipp($lepesek))
""",
    ),
    (
        "Első előfordulásnál hibával leáll, mert nincs miből választania.",
        """
def tipp(lepesek):
    utana = {}
    for elozo, kovetkezo in zip(lepesek, lepesek[1:]):
        if elozo == lepesek[-1]:
            utana[kovetkezo] = utana.get(kovetkezo, 0) + 1
    legjobb = max(utana, key=lambda mit: utana[mit])
    return legjobb, utana[legjobb], sum(utana.values())

print(tipp($lepesek))
""",
    ),
]

JELEK = ["kő", "papír", "olló"]


def make(rng):
    a, b, c = rng.sample(JELEK, 3)
    kozep = [rng.choice(JELEK) for _ in range(rng.randint(2, 4))]
    return {"lepesek": [c, a, b, a, b, *kozep, a, c, c, a]}


def cases(rng, v):
    groups = [
        (v["lepesek"],),
        (["kő", "kő", "papír", "olló"],),
        (["kő", "papír", "kő", "olló", "kő"],),
        (["olló"],),
        (["papír", "papír", "papír"],),
        (["olló", "olló", "papír", "olló", "papír", "kő", "olló"],),
    ]
    return [{"call": f"tipp({', '.join(repr(arg) for arg in args)})"} for args in groups]
