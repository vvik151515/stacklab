import unicodedata


def kulcs(szoveg):
    """Keresésre alkalmas alak: kisbetűs, ékezet és láthatatlan jelek nélkül."""
    bontott = unicodedata.normalize("NFD", szoveg)
    betuk = [k for k in bontott if not unicodedata.combining(k) and k not in "\u200b\u00ad"]
    return " ".join("".join(betuk).lower().split())


def keres(cimek, minta):
    """A mintát tartalmazó címek, eredeti alakban."""
    keresett = kulcs(minta)
    if not keresett:
        return []
    return [kulcs(cim) for cim in cimek if keresett in kulcs(cim)]


cimek = ["Árvíztűrő tükörfúrógép", "Őszi kert", "Az öreg halász"]
print(kulcs("  Őszi   KERT "))
print(keres(cimek, "arvizturo"))
