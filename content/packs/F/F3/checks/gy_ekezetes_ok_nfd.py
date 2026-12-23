import unicodedata


def bont(szoveg):
    return " ".join(unicodedata.normalize("NFD", szoveg).lower().split())


def csupasz(szoveg):
    return "".join([k for k in bont(szoveg) if not unicodedata.combining(k)])


def keres(cimek, minta):
    if not minta.split():
        return []
    ekezetes = any(unicodedata.combining(k) for k in bont(minta))
    talalt = []
    for cim in cimek:
        if ekezetes and unicodedata.normalize("NFC", bont(minta)) in unicodedata.normalize("NFC", bont(cim)):
            talalt.append(cim)
        elif not ekezetes and csupasz(minta) in csupasz(cim):
            talalt.append(cim)
    return talalt
