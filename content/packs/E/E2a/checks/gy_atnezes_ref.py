folder.write(
    "foglalas.py",
    '''def osszevon(foglalasok):
    eredmeny = []
    for kezdet, veg in sorted(foglalasok):
        if eredmeny and kezdet <= eredmeny[-1][1]:
            eredmeny[-1] = (eredmeny[-1][0], max(veg, eredmeny[-1][1]))
        else:
            eredmeny.append((kezdet, veg))
    return eredmeny
''',
)
folder.write(
    "teszt_foglalas.py",
    '''from foglalas import osszevon

for bemenet, vart in [
    ([], []),
    ([(9, 10), (10, 11)], [(9, 11)]),
    ([(9, 14), (10, 11)], [(9, 14)]),
    ([(16, 18), (9, 11), (10, 12)], [(9, 12), (16, 18)]),
    ([(9, 10), (11, 12)], [(9, 10), (11, 12)]),
]:
    eredeti = list(bemenet)
    kapott = osszevon(bemenet)
    assert kapott == vart, f"{eredeti}: {vart} kellene, de {kapott} lett"
    assert bemenet == eredeti, "megváltozott a kapott lista"
''',
)
folder.write(
    "atnezes.md",
    '''# Átnézés

## Kérés
- új lista
- egymásba érők együtt

## Ellenpélda
[(9, 14), (10, 11)]: kapott [(9, 11)], várt [(9, 14)].

## Döntés
Javítom, mert az alapötlet jó, és a három hiba helye ismert.''',
)
