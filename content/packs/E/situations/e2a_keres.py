TITLE = "Mi maradt ki a kérésből?"
CHAPTER = "E2a"
OBJECTIVES = "E2a.o1"

TASK = """
Egy kollégád AI-tól szeretne függvényeket kérni számlistákhoz, és minden kéréshez példákat ír. Ellenőrizd a példáit: melyik különleges esetet nem mutatja meg egyik sem?

Írj egy `hianyzik(peldak)` függvényt. A `peldak` listák listája: a kérésben szereplő példabemenetek. Az eredmény a hiányzó esetek neve, ebben a sorrendben:

- `"üres"`: egyik példa sem üres lista;
- `"egyelemű"`: egyik sem pontosan egy elemű;
- `"ismétlődő"`: egyikben sincs két egyforma szám;
- `"negatív"`: egyikben sincs nullánál kisebb szám;
- `"rendezetlen"`: mindegyik növekvő (vagy egyenlő) sorrendben van.

Írd ki az eredményt ezekre a példákra: `$peldak`.
"""
SOLUTION = """
def hianyzik(peldak):
    esetek = {
        "üres": lambda p: len(p) == 0,
        "egyelemű": lambda p: len(p) == 1,
        "ismétlődő": lambda p: len(set(p)) < len(p),
        "negatív": lambda p: any(szam < 0 for szam in p),
        "rendezetlen": lambda p: list(p) != sorted(p),
    }
    return [nev for nev, talal in esetek.items() if not any(talal(p) for p in peldak)]


print(hianyzik($peldak))
"""
WHY = """
Egy különleges eset akkor van meg, ha **legalább egy** példa mutatja; akkor hiányzik, ha egyik sem. Ez az `any` és a `not any` különbsége.

A lista nem csak ehhez a kollégához jó. Mielőtt bármilyen listás feladathoz kódot kérsz, nézd végig: amelyik esetre nincs példád, ott a válasz helyetted fog dönteni.
"""
MISTAKES = [
    (
        "Akkor is hiányzónak veszi az esetet, ha csak az egyik példa nem mutatja.",
        """
def hianyzik(peldak):
    esetek = {
        "üres": lambda p: len(p) == 0,
        "egyelemű": lambda p: len(p) == 1,
        "ismétlődő": lambda p: len(set(p)) < len(p),
        "negatív": lambda p: any(szam < 0 for szam in p),
        "rendezetlen": lambda p: list(p) != sorted(p),
    }
    return [nev for nev, talal in esetek.items() if not all(talal(p) for p in peldak)]


print(hianyzik($peldak))
""",
    ),
    (
        "A nullát is negatívnak számolja.",
        """
def hianyzik(peldak):
    esetek = {
        "üres": lambda p: len(p) == 0,
        "egyelemű": lambda p: len(p) == 1,
        "ismétlődő": lambda p: len(set(p)) < len(p),
        "negatív": lambda p: any(szam <= 0 for szam in p),
        "rendezetlen": lambda p: list(p) != sorted(p),
    }
    return [nev for nev, talal in esetek.items() if not any(talal(p) for p in peldak)]


print(hianyzik($peldak))
""",
    ),
    (
        "Az ismétlődést csak a szomszédos elemek között veszi észre.",
        """
def hianyzik(peldak):
    esetek = {
        "üres": lambda p: len(p) == 0,
        "egyelemű": lambda p: len(p) == 1,
        "ismétlődő": lambda p: any(a == b for a, b in zip(p, p[1:])),
        "negatív": lambda p: any(szam < 0 for szam in p),
        "rendezetlen": lambda p: list(p) != sorted(p),
    }
    return [nev for nev, talal in esetek.items() if not any(talal(p) for p in peldak)]


print(hianyzik($peldak))
""",
    ),
]


def make(rng):
    pool = [[], [7], sorted(rng.sample(range(1, 30), 3)), [4, 9, 4], [-3, 2, 8], [9, 5, 1], [0, 6]]
    return {"peldak": rng.sample(pool, 3)}


def cases(rng, v):
    calls = [v["peldak"], [], [[]], [[1, 2, 3]], [[0, 0]], [[5, 1, 5]], [[], [-1], [3, 2, 2]], [[-2, -1], [0]]]
    return [{"call": f"hianyzik({c!r})"} for c in calls]
