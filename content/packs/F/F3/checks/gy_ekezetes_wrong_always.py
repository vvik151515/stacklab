import unicodedata


def egyseges(szoveg):
    return " ".join(unicodedata.normalize("NFC", szoveg).lower().split())


def kulcs(szoveg):
    bontott = unicodedata.normalize("NFD", egyseges(szoveg))
    return "".join([k for k in bontott if not unicodedata.combining(k)])


def keres(cimek, minta):
    keresett = kulcs(minta)
    if not keresett:
        return []
    return [cim for cim in cimek if keresett in kulcs(cim)]
