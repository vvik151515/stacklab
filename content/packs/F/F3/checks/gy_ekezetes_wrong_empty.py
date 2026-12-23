import unicodedata


def egyseges(szoveg):
    return " ".join(unicodedata.normalize("NFC", szoveg).lower().split())


def kulcs(szoveg):
    bontott = unicodedata.normalize("NFD", egyseges(szoveg))
    return "".join([k for k in bontott if not unicodedata.combining(k)])


def keres(cimek, minta):
    pontos = egyseges(minta)
    if pontos == kulcs(minta):
        return [cim for cim in cimek if pontos in kulcs(cim)]
    return [cim for cim in cimek if pontos in egyseges(cim)]
