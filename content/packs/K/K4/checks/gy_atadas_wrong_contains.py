def teszt_e(nev):
    return nev.startswith("teszt_") and nev.endswith(".py")


def hianyok(fajlok):
    hibak = []
    van_teszt = any(teszt_e(nev) for nev in fajlok)
    if "README.md" not in fajlok:
        hibak.append("nincs README.md")
    if not van_teszt:
        hibak.append("nincs teszt")
    if "README.md" not in fajlok:
        return hibak
    programok = []
    for sor in fajlok["README.md"].split("\n"):
        szavak = sor.split()
        if "python" in szavak[:-1]:
            programok.append(szavak[szavak.index("python") + 1])
    for nev in programok:
        if nev not in fajlok:
            hibak.append(f"nincs ilyen program: {nev}")
    letezo = [nev for nev in programok if nev in fajlok]
    if all(teszt_e(nev) for nev in letezo):
        hibak.append("a README nem írja le az indítást")
    if van_teszt and not any(teszt_e(nev) for nev in letezo):
        hibak.append("a README nem írja le a tesztet")
    return hibak


print(hianyok({
    "README.md": "# Locsoló\n\n    python program.py\n    python teszt_locsolo.py\n",
    "program.py": "print('kész')",
    "teszt_locsolas.py": "assert True",
}))
