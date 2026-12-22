folder.write(
    "egyik/szamol.py",
    '''def ar(db):
    return db * 100


def sor(db):
    return f"{db * 100} Ft"
''',
)
folder.write(
    "egyik/program.py",
    '''from szamol import sor

print(sor(3))''',
)
folder.write(
    "egyik/teszt_szamol.py",
    '''from szamol import ar, sor

assert ar(3) == 300
assert sor(3) == "300 Ft"
''',
)
folder.write(
    "egyik/README.md",
    '''# Egyik

    python program.py
    python teszt_szamol.py
''',
)
folder.git("-C", "egyik", "init", "-q")
folder.git("-C", "egyik", "add", "-A")
folder.git("-C", "egyik", "commit", "-q", "-m", "Árszámoló")
folder.replace(
    "egyik/szamol.py",
    '''f"{db * 100} Ft"''',
    '''f"{ar(db)} Ft"''',
)
folder.git("-C", "egyik", "add", "-A")
folder.git("-C", "egyik", "commit", "-q", "-m", "Átalakítás: a szorzó külön függvényben")
