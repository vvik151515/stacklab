NAPLO = """commit Olcsóbb tea

etlap.py
commit Revert "Olcsóbb tea"

etlap.py
commit Limonádé az étlapra

etlap.py
README.md"""


def forro(naplo, legalabb):
    darab = {}
    szamit = False
    for sor in naplo.split("\n"):
        if sor.startswith("commit "):
            szamit = szamit or not sor.startswith("commit Revert ")
        elif sor and szamit:
            darab[sor] = darab.get(sor, 0) + 1
    parok = [(fajl, db) for fajl, db in darab.items() if db >= legalabb]
    return sorted(parok, key=lambda par: (-par[1], par[0]))


print(forro(NAPLO, 1))
