def teljes_kieses(kiesesek):
    osszes = 0
    eddig = None
    kiesesek.sort()
    for kezdet, veg in kiesesek:
        if eddig is None or kezdet > eddig:
            osszes += veg - kezdet
            eddig = veg
        elif veg > eddig:
            osszes += veg - eddig
            eddig = veg
    return osszes
