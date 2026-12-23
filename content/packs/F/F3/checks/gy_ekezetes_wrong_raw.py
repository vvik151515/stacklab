import unicodedata


def egyseges(szoveg):
    return " ".join(unicodedata.normalize("NFC", szoveg).lower().split())


def kulcs(szoveg):
    bontott = unicodedata.normalize("NFD", egyseges(szoveg))
    return "".join([k for k in bontott if not unicodedata.combining(k)])


def keres(cimek, minta):
    if not kulcs(minta):
        return []
    if all(ord(k) < 128 for k in minta):
        return [cim for cim in cimek if kulcs(minta) in kulcs(cim)]
    return [cim for cim in cimek if minta in cim]
