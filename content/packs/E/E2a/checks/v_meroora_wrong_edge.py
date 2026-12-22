def fogyasztas(allasok):
    """A szomszédos állások különbsége; a számláló 9999 után 0-ról indul."""
    return [(uj - regi) % 10000 for regi, uj in zip(allasok, allasok[1:])]

def teszt(fogyasztas):
    esetek = [
        ([], []),
        ([120], []),
        ([120, 135, 151], [15, 16]),
        ([120, 120], [0]),
    ]
    for allasok, vart in esetek:
        eredeti = list(allasok)
        kapott = fogyasztas(allasok)
        assert kapott == vart, f"{eredeti}: {vart} kellene, de {kapott} lett"
        assert allasok == eredeti, f"{eredeti}: a kapott lista megváltozott"

teszt(fogyasztas)
print("rendben")
