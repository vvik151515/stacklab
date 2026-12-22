def hianyzik(fuggvenyek, verzio):
    return [nev for nev, ettol in fuggvenyek.items() if str(ettol) > str(verzio)]


print(hianyzik({"removeprefix": (3, 9), "zfill": (2, 2)}, (3, 8)))
