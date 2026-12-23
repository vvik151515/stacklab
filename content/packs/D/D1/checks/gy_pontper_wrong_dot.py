def talalatok(utvonal, parancs):
    parancs = parancs.lower()
    nevek = [parancs] if "." in parancs else [f"{parancs}.exe", f"{parancs}.cmd"]
    return [f"{mappa}/{nev}" for mappa, fajlok in utvonal for nev in nevek if nev in fajlok]


def indul(utvonal, parancs, itt):
    mind = talalatok([("itt", itt)] if parancs.startswith("./") else utvonal, parancs)
    return mind[0] if mind else None


def tanacs(utvonal, parancs, itt):
    if indul(utvonal, parancs, itt):
        return None
    return "./" + parancs if talalatok([("itt", itt)], parancs) else None
