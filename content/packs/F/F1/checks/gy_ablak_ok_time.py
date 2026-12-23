import math

EGYSEG = {"B": 1}
for hatvany, betu in enumerate("kMGT", 1):
    EGYSEG[betu + "B"] = 1000**hatvany
    EGYSEG[betu.upper() + "iB"] = 1024**hatvany


def bajtban(mennyiseg, egyseg):
    if egyseg not in EGYSEG:
        return None
    return round(mennyiseg * EGYSEG[egyseg])


def felirat(mp):
    egesz = math.ceil(mp)
    return f"{egesz // 3600} ó {egesz % 3600 // 60} p {egesz % 60} mp"


def masodperc(bajtok, mbit, szazalek=100):
    return bajtok * 8 / (mbit * 1000**2) * 100 / szazalek


def ejszakak(mp, ora):
    return math.ceil(mp / (ora * 3600))
