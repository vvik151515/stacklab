folder.write(
    "jegyek.py",
    '''"""Mozijegyek ára."""

ARAK = {"felnőtt": 2400, "diák": 1800, "nyugdíjas": 1500}


def osszesen(jegyek):
    """Öt vagy több jegynél a legolcsóbb ingyen van."""
    arak = sorted(ARAK[jegy] for jegy in jegyek)
    if len(arak) > 5:
        arak = arak[:-1]
    return sum(arak)
''',
)
folder.write(
    "teszt_jegyek.py",
    '''from jegyek import osszesen

ESETEK = [
    ([], 0),
    (["felnőtt"], 2400),
    (["felnőtt", "diák"], 4200),
    (["diák"] * 6, 9000),
]

for jegyek, vart in ESETEK:
    kapott = osszesen(jegyek)
    assert kapott == vart, f"{jegyek}: {vart} kellene, de {kapott} lett"
print("rendben")
''',
)
folder.write(
    "README.md",
    '''# Mozijegyek

Kiszámolja egy társaság jegyeinek árát.

    python teszt_jegyek.py
''',
)
folder.git("init", "-q")
folder.commit("Jegyárak és csoportkedvezmény")
folder.write(
    "bejelentesek.txt",
    '''1. bejelentés, a nézőtől
Öten voltunk, mind diákok. A kiírás szerint öt jegytől a legolcsóbb ingyen
van, mégis 9000 forintot fizettünk.

2. bejelentés, a pénztártól
Egy hatfős csoportban öt felnőtt volt és egy nyugdíjas. A program 11 100
forintot kért. Kézzel 12 000 jön ki.
''',
)
folder.commit("Két bejelentés a pénztárból")
