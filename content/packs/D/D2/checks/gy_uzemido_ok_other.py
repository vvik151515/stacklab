folder.write(
    "uzemido.py",
    '''"""Üzemidő olvasható alakban."""


def olvashato(masodperc):
    nap, maradek = divmod(masodperc, 86400)
    ora, maradek = divmod(maradek, 3600)
    perc = maradek // 60
    reszek = []
    if nap > 0:
        reszek.append(f"{nap} nap")
    if ora > 0:
        reszek.append(f"{ora} óra")
    if perc > 0:
        reszek.append(f"{perc} perc")
    if not reszek:
        return "0 perc"
    return ", ".join(reszek)
''',
)
folder.write(
    "teszt_uzemido.py",
    '''from uzemido import olvashato

for masodperc, vart in [(86400, '1 nap'), (59, '0 perc'), (183900, '2 nap, 3 óra, 5 perc')]:
    kapott = olvashato(masodperc)
    assert kapott == vart, f"{masodperc}: {vart} kellene, de {kapott} lett"
print("rendben")
''',
)
