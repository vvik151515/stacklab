NAPLO = """commit Olcsóbb tea

etlap.py
commit Revert "Olcsóbb tea"

etlap.py
commit Limonádé az étlapra

etlap.py
README.md"""


def forro(naplo, legalabb, utolso=None):
    darab = {}
    szamit = False
    eddig = 0
    for sor in naplo.split("\n"):
        if sor.startswith("commit "):
            szamit = not sor.startswith("commit Revert ")
            if szamit:
                eddig += 1
            if utolso is not None and eddig > utolso + 1:
                break
        elif sor and szamit and not sor.endswith(".md"):
            darab[sor] = darab.get(sor, 0) + 1
    parok = [(fajl, db) for fajl, db in darab.items() if db >= legalabb]
    return sorted(parok, key=lambda par: (-par[1], par[0]))


print(forro(NAPLO, 1))
print(forro(NAPLO, 1, 1))
