def kijelzo(szoveg, szelesseg):
    szoveg = " ".join(szoveg.split())
    if len(szoveg) <= szelesseg:
        return szoveg
    return szoveg[: szelesseg - 1] + "…"
