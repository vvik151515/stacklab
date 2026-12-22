folder.write(
    "figyelo/allapot.py",
    '''def leghosszabb(meresek):
    sor = leg = 0
    for jo in meresek:
        sor = 0 if jo else sor + 1
        leg = max(leg, sor)
    return leg
''',
)
folder.write(
    "figyelo/figyelo.py",
    '''from allapot import leghosszabb

print(leghosszabb([True, False]))''',
)
folder.write(
    "figyelo/teszt_allapot.py",
    '''from allapot import leghosszabb

for be, vart in [([], 0), ([True], 0), ([False], 1), ([False, False, True, False], 2), ([True, False, False], 2)]:
    assert leghosszabb(be) == vart, (be, vart)
print("rendben")''',
)
folder.write(
    "bolt/arak.py",
    '''AFA = 27


def brutto(netto):
    return round(netto * (100 + AFA) / 100)


print(brutto(100))
''',
)
folder.write(
    "bolt/teszt_arak.py",
    '''from arak import brutto

for be, vart in [(0, 0), (100, 127), (1, 1), (1000, 1270), (10, 13)]:
    assert brutto(be) == vart, (be, vart)
print("rendben")''',
)
