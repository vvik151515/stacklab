TITLE = "Ki indulhat az evezőstúrán?"
CHAPTER = "P7"
OBJECTIVES = "P7.o4 P7.o5 P7.o6"

TASK = """
Egy evezőstúra szervezője három névsort kap, mindegyiket máshonnan: a jelentkezőkét, a befizetőkét és azokét, akik leadták az úszásról szóló nyilatkozatot. A sorrend mindegyikben más, és egy név többször is előfordulhat.

Írj egy `ellenoriz(jelentkezett, fizetett, nyilatkozott)` függvényt, amely egy három kulcsos szótárt ad vissza:

- `"indulhat"`: aki mindhárom névsorban szerepel;
- `"hiányos"`: aki jelentkezett, de a másik kettő közül legalább az egyik hiányzik;
- `"visszautalás"`: aki fizetett, de nem jelentkezett.

Mindhárom érték rendezett lista, ismétlődés nélkül; ha nincs benne senki, üres. A program végén írd ki az eredményt ezekre: `$jelentkezett`, `$fizetett`, `$nyilatkozott`.
"""
SOLUTION = """
def ellenoriz(jelentkezett, fizetett, nyilatkozott):
    kesz = set(jelentkezett).intersection(fizetett, nyilatkozott)
    return {
        "indulhat": sorted(kesz),
        "hiányos": sorted(set(jelentkezett).difference(kesz)),
        "visszautalás": sorted(set(fizetett).difference(jelentkezett)),
    }


print(ellenoriz($jelentkezett, $fizetett, $nyilatkozott))
"""
WHY = """
Mindhárom kérdés arról szól, ki van benne az egyik névsorban, és ki nincs a másikban, a sorrend és az ismétlődés pedig nem számít: ez a halmaz feladata. Aki indulhat, az a három névsor metszete; aki hiányos, az a többi jelentkező; a visszautalás pedig a másik irányú különbség.

Ha egy eredményt felhasználsz a következőben (`kesz`), a két lista biztosan nem mond ellent egymásnak: minden jelentkező pontosan az egyikben szerepel.
"""
MISTAKES = [
    (
        "A hiányosak közé csak az került, akinél mindkettő hiányzik; elég, ha az egyik nincs meg.",
        """
def ellenoriz(jelentkezett, fizetett, nyilatkozott):
    return {
        "indulhat": sorted(set(jelentkezett).intersection(fizetett, nyilatkozott)),
        "hiányos": sorted(set(jelentkezett).difference(fizetett, nyilatkozott)),
        "visszautalás": sorted(set(fizetett).difference(jelentkezett)),
    }

print(ellenoriz($jelentkezett, $fizetett, $nyilatkozott))
""",
    ),
    (
        "A visszautalásnál fordított a különbség iránya: azok vannak benne, akik jelentkeztek, de nem fizettek.",
        """
def ellenoriz(jelentkezett, fizetett, nyilatkozott):
    kesz = set(jelentkezett).intersection(fizetett, nyilatkozott)
    return {
        "indulhat": sorted(kesz),
        "hiányos": sorted(set(jelentkezett).difference(kesz)),
        "visszautalás": sorted(set(jelentkezett).difference(fizetett)),
    }

print(ellenoriz($jelentkezett, $fizetett, $nyilatkozott))
""",
    ),
    (
        "Aki kétszer szerepel egy névsorban, az eredményben is kétszer van.",
        """
def ellenoriz(jelentkezett, fizetett, nyilatkozott):
    kesz = [n for n in jelentkezett if n in fizetett and n in nyilatkozott]
    return {
        "indulhat": sorted(kesz),
        "hiányos": sorted([n for n in jelentkezett if n not in kesz]),
        "visszautalás": sorted([n for n in fizetett if n not in jelentkezett]),
    }

print(ellenoriz($jelentkezett, $fizetett, $nyilatkozott))
""",
    ),
]

NAMES = ["Anna", "Bence", "Csilla", "Dani", "Emese", "Feri", "Gabi", "Hanna", "Imre", "Judit"]


def lists(rng):
    ok1, ok2, unpaid, unsigned, nothing, stranger, other = rng.sample(NAMES, 7)
    joined = [ok1, unpaid, ok2, nothing, unsigned]
    rng.shuffle(joined)
    paid = rng.sample([ok1, ok2, unsigned, stranger], 4)
    signed = rng.sample([ok1, ok2, unpaid, other], 4)
    return [*joined, ok1], [*paid, ok2, stranger], signed


def make(rng):
    joined, paid, signed = lists(rng)
    return {"jelentkezett": joined, "fizetett": paid, "nyilatkozott": signed}


def cases(rng, v):
    a, b = rng.sample(NAMES, 2)
    groups = [
        (v["jelentkezett"], v["fizetett"], v["nyilatkozott"]),
        lists(rng),
        ([a, b], [b, a], [a, b, a]),
        ([a], [], []),
        ([], [b, b], [b]),
        ([], [], []),
    ]
    return [{"call": f"ellenoriz({j}, {p}, {s})"} for j, p, s in groups]
