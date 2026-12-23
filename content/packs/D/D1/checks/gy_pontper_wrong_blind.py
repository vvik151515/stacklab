def talalatok(utvonal, parancs):
    parancs = parancs.lower()
    nevek = [parancs] if "." in parancs else [f"{parancs}.exe", f"{parancs}.cmd"]
    return [f"{mappa}/{nev}" for mappa, fajlok in utvonal for nev in nevek if nev in fajlok]


def indul(utvonal, parancs, itt):
    if parancs.startswith("./"):
        mind = talalatok([("itt", itt)], parancs[2:])
    else:
        mind = talalatok(utvonal, parancs)
    return mind[0] if mind else None


def tanacs(utvonal, parancs, itt):
    return None if indul(utvonal, parancs, itt) else "./" + parancs
