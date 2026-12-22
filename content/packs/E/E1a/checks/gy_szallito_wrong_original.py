RENDELES = ["gulyás:60", "hagymaleves:67", "gulyás:20", "rántott hús:80"]
HAGYMA_GRAMM = {"gulyás": 150, "hagymaleves": 200}
ZSAK_KG = 5


def adagok(rendeles):
    return [(sor.split(":")[0], int(sor.split(":")[1])) for sor in rendeles]


def osszevon(parok):
    ossz = {}
    for etel, db in parok:
        ossz[etel] = ossz.get(etel, 0) + db
    return ossz


def grammok(ossz):
    return {etel: db * HAGYMA_GRAMM[etel] for etel, db in ossz.items() if etel in HAGYMA_GRAMM}


def kilok(gramm):
    return round(sum(gramm.values()) / 1000)


def zsakok(kg):
    return int(-(-kg // ZSAK_KG))


def hagyma(rendeles):
    return zsakok(kilok(grammok(osszevon(adagok(rendeles)))))


print(hagyma(RENDELES))
