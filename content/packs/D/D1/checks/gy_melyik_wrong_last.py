UTVONAL = [
    ("rendszer", {"where.exe", "tar.exe"}),
    ("python312", {"python.exe", "pythonw.exe"}),
    ("eszkozok", {"code.cmd", "python.cmd"}),
    ("python39", {"python.exe"}),
]


def talalatok(utvonal, parancs):
    """Minden illeszkedő fájl, a keresés sorrendjében."""
    parancs = parancs.lower()
    nevek = [parancs] if "." in parancs else [f"{parancs}.exe", f"{parancs}.cmd"]
    return [f"{mappa}/{nev}" for mappa, fajlok in utvonal for nev in nevek if nev in fajlok]


def indul(utvonal, parancs):
    mind = talalatok(utvonal, parancs)
    return mind[-1] if mind else None


def rejtve(utvonal, parancs):
    return talalatok(utvonal, parancs)[1:]


print(indul(UTVONAL, "python"))
print(rejtve(UTVONAL, "python"))
print(indul(UTVONAL, "Code"))
