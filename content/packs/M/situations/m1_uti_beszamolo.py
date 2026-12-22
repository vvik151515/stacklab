TITLE = "Tényleg ezt írták a vendégek?"
CHAPTER = "M1"
OBJECTIVES = "M1.o4"

TASK = """
Egy szálloda a vendégek véleményéből automatikusan írat rövid mondatokat a honlapjára. Panasz érkezett, hogy olyat is kiírtak, amit senki nem mondott. Mostantól minden mondat mellé jelzés kerül.

Írj egy `eredet(velemenyek, mondat)` függvényt. A lehetséges eredmények, ebben a sorrendben vizsgálva:

- `"idézet"`: a mondat szó szerint szerepel a vélemények között;
- `"összerakott"`: a teljes mondat nem szerepel, de minden szomszédos szópárja előfordul valamelyik véleményben, egymás mellett;
- `"idegen"`: van olyan szomszédos szópárja, amelyet senki nem írt le.

A vélemények és a mondat már kisbetűsek, írásjel nélkül; a szavakat egy szóköz választja el, és minden mondat legalább két szóból áll.

A program végén írd ki az eredményt a `$mondat` mondatra, ezekkel a véleményekkel: `$velemenyek`
"""
SOLUTION = """
def parok(mondat):
    szavak = mondat.split()
    return list(zip(szavak, szavak[1:]))


def eredet(velemenyek, mondat):
    if mondat in velemenyek:
        return "idézet"
    ismert = {par for velemeny in velemenyek for par in parok(velemeny)}
    if all(par in ismert for par in parok(mondat)):
        return "összerakott"
    return "idegen"


print(eredet($velemenyek, "$mondat"))
"""
WHY = """
Az `összerakott` a legveszélyesebb eset. Minden részlete valódi véleményből származik, ezért ismerősen és hihetően hangzik, de az állítást így senki nem mondta. Pontosan ilyen mondatokat ír egy szópármodell.

A szavak egyenkénti ellenőrzése ezt nem veszi észre: ott az is megfelelne, ahol két ismert szó soha nem állt egymás mellett. A párok halmaza szigorúbb, de az igazságot az sem bizonyítja; azt csak az `idézet` igazolja.
"""
MISTAKES = [
    (
        "Csak azt nézi, ismertek-e a szavak, és nem azt, álltak-e egymás mellett.",
        """
def eredet(velemenyek, mondat):
    if mondat in velemenyek:
        return "idézet"
    ismert = {szo for v in velemenyek for szo in v.split()}
    if all(szo in ismert for szo in mondat.split()):
        return "összerakott"
    return "idegen"

print(eredet($velemenyek, "$mondat"))
""",
    ),
    (
        "Elég neki egyetlen ismert szópár: `any` áll az `all` helyén.",
        """
def parok(mondat):
    szavak = mondat.split()
    return list(zip(szavak, szavak[1:]))

def eredet(velemenyek, mondat):
    if mondat in velemenyek:
        return "idézet"
    ismert = {par for v in velemenyek for par in parok(v)}
    if any(par in ismert for par in parok(mondat)):
        return "összerakott"
    return "idegen"

print(eredet($velemenyek, "$mondat"))
""",
    ),
    (
        "Egy vélemény részletét is idézetnek veszi, pedig a teljes mondatnak kell egyeznie.",
        """
def parok(mondat):
    szavak = mondat.split()
    return list(zip(szavak, szavak[1:]))

def eredet(velemenyek, mondat):
    if any(mondat in v for v in velemenyek):
        return "idézet"
    ismert = {par for v in velemenyek for par in parok(v)}
    if all(par in ismert for par in parok(mondat)):
        return "összerakott"
    return "idegen"

print(eredet($velemenyek, "$mondat"))
""",
    ),
]

THINGS = ["reggeli", "szoba", "medence", "kilátás"]
GOOD = ["nagyon finom", "tágas és csendes", "nagyon szép", "nagyon tiszta"]


def make(rng):
    a, b, c = rng.sample(THINGS, 3)
    reviews = [f"a {a} nagyon szép volt", f"a {b} nagyon hideg volt", f"a {c} sajnos kicsi volt reggel"]
    rng.shuffle(reviews)
    return {"velemenyek": reviews, "mondat": f"a {b} nagyon szép volt"}


def cases(rng, v):
    reviews = v["velemenyek"]
    a = next(r for r in reviews if "szép" in r).split()[1]
    b = next(r for r in reviews if "hideg" in r).split()[1]
    c = next(r for r in reviews if "kicsi" in r).split()[1]
    sentences = [
        v["mondat"],
        f"a {a} nagyon szép volt",
        f"a {c} nagyon szép volt",
        f"a {b} kicsi volt",
        f"a {a} nagyon hideg volt reggel",
        "nagyon szép volt",
        "ingyen volt",
    ]
    return [{"call": f"eredet({reviews!r}, {s!r})"} for s in sentences]
