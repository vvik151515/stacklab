def dij(perc, elektromos=False):
    if perc <= 30:
        return 0
    orak = (perc - 30) // 60 + 1
    osszesen = min(600 * orak, 4200)
    if elektromos and not perc > 360:
        return osszesen // 2
    return osszesen


for perc in [30, 31, 90, 91, 600]:
    print(perc, dij(perc), dij(perc, True))
