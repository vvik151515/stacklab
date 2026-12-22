import unicodedata


def kulcs(szoveg):
    """Keresésre alkalmas alak: kisbetűs, ékezet és láthatatlan jelek nélkül."""
    csere = {"á": "a", "é": "e", "í": "i", "ó": "o", "ö": "o", "ő": "o", "ú": "u", "ü": "u"}
    betuk = [csere.get(k, k) for k in szoveg.lower() if k not in "\u200b\u00ad"]
    return " ".join("".join(betuk).lower().split())


def keres(cimek, minta):
    """A mintát tartalmazó címek, eredeti alakban."""
    keresett = kulcs(minta)
    if not keresett:
        return []
    return [cim for cim in cimek if keresett in kulcs(cim)]


cimek = ["Árvíztűrő tükörfúrógép", "Őszi kert", "Az öreg halász"]
print(kulcs("  Őszi   KERT "))
print(keres(cimek, "arvizturo"))
