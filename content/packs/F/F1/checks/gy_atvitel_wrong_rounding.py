import math

EGYSEG = {"B": 1}
for hatvany, betu in enumerate("kMGT", 1):
    EGYSEG[betu + "B"] = 1000**hatvany
    EGYSEG[betu.upper() + "iB"] = 1024**hatvany


def bajtban(mennyiseg, egyseg):
    """A méret bájtban, egészre kerekítve; ismeretlen egységre None."""
    if egyseg not in EGYSEG:
        return None
    return round(mennyiseg * EGYSEG[egyseg])


def masodperc(bajtok, mbit):
    """Ennyi bájt átvitelének ideje mbit Mbit/s sebességgel."""
    return bajtok * 8 / (mbit * 1000**2)


def felirat(mp):
    """Óra, perc, másodperc; a tört másodperc felfelé kerekítve."""
    egesz = int(mp)
    return f"{egesz // 3600} ó {egesz % 3600 // 60} p {math.ceil(mp % 60)} mp"


print(felirat(masodperc(bajtban(4.7, "GB"), 100)))
