def felorak(perc):
    return -(-perc // 30)

def dij(perc, berletes):
    fizetendo = felorak(perc)
    if berletes and fizetendo > 0:
        fizetendo -= 1
    return fizetendo * 900

def teszt(dij):
    esetek = [
        (0, 0, 0),
        (1, 900, 0),
        (29, 900, 0),
        (30, 900, 0),
        (31, 1800, 900),
        (60, 1800, 900),
        (61, 2700, 1800),
    ]
    for perc, alap, berlettel in esetek:
        kapott = dij(perc, False)
        assert kapott == alap, f"{perc} perc: {alap} kellene, de {kapott} lett"
        kapott = dij(perc, berletes=True)
        assert kapott == berlettel, f"{perc} perc bérlettel: {berlettel} kellene, de {kapott} lett"

teszt(dij)
print("rendben")
