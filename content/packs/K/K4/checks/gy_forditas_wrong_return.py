def teszt_e(nev):
    return nev.startswith("teszt_") and nev.endswith(".py")


def parancsok(szoveg):
    programok = []
    for sor in szoveg.split("\n"):
        szavak = sor.split()
        if len(szavak) >= 2 and szavak[0] == "python":
            programok.append(szavak[1])
    return programok


def leiras_hianyai(szoveg, fajlok):
    hibak = []
    letezo = []
    for nev in parancsok(szoveg):
        if nev in fajlok:
            letezo.append(nev)
        else:
            hibak.append(f"nincs ilyen program: {nev}")
    if all(teszt_e(nev) for nev in letezo):
        hibak.append("a README nem írja le az indítást")
    van_teszt = any(teszt_e(nev) for nev in fajlok)
    if van_teszt and not any(teszt_e(nev) for nev in letezo):
        hibak.append("a README nem írja le a tesztet")
    return hibak


def hianyok(fajlok):
    hibak = []
    if "README.md" not in fajlok:
        return ["nincs README.md"]
    if not any(teszt_e(nev) for nev in fajlok):
        hibak.append("nincs teszt")
    for nev in sorted(fajlok):
        if nev.startswith("README") and nev.endswith(".md"):
            for hiba in leiras_hianyai(fajlok[nev], fajlok):
                hibak.append(f"{nev}: {hiba}")
    return hibak


print(
    hianyok(
        {
            "README.md": "# Locsoló\n\n    python program.py\n    python teszt_locsolas.py\n",
            "README.en.md": "# Watering\n\n    python program.py\n",
            "program.py": "print('kész')",
            "teszt_locsolas.py": "assert True",
        }
    )
)
