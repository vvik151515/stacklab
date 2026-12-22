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
    '''f"{ar(db)} forint"''',
)
folder.git("-C", "egyik", "add", "-A")
folder.git("-C", "egyik", "commit", "-q", "-m", "Átalakítás: a szorzó külön függvényben")
folder.replace(
    "egyik/szamol.py",
    '''forint''',
    '''Ft''',
)
folder.git("-C", "egyik", "add", "-A")
folder.git("-C", "egyik", "commit", "-q", "-m", "Megint forint helyett Ft")
folder.write(
    "masik/szamol.py",
    '''def atlag(l):
    return sum(l) / len(l)
''',
)
folder.write(
    "masik/program.py",
    '''from szamol import atlag

print(atlag([1, 2]))''',
)
folder.write(
    "masik/teszt_szamol.py",
    '''from szamol import atlag

assert atlag([1, 3]) == 2
''',
)
folder.write(
    "masik/README.md",
    '''# Másik

    python program.py
    python teszt_szamol.py
''',
)
folder.git("-C", "masik", "init", "-q")
folder.git("-C", "masik", "add", "-A")
folder.git("-C", "masik", "commit", "-q", "-m", "Átlagoló")
folder.replace(
    "masik/szamol.py",
    '''sum(l) / len(l)''',
    '''sum(l) / len(l) if l else 0''',
)
folder.replace(
    "masik/teszt_szamol.py",
    '''== 2
''',
    '''== 2
assert atlag([]) == 0
''',
)
folder.git("-C", "masik", "add", "-A")
folder.git("-C", "masik", "commit", "-q", "-m", "Javítás: nullára sem áll le")
