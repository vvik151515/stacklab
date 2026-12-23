def dij(perc, elektromos=False, hetvege=False):
    ingyenes = 60 if hetvege else 30
    legtobb = 4200 if hetvege else 4800
    if perc <= ingyenes:
        return 0
    fizetos = perc - ingyenes
    orak = (fizetos + 59) // 60
    osszesen = min(600 * orak, legtobb)
    if elektromos and not perc > 360:
        return osszesen // 2
    return osszesen


for perc in [30, 31, 60, 90, 600]:
    print(perc, dij(perc), dij(perc, False, True), dij(perc, True))
