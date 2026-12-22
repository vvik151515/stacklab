def teljes_kieses(kiesesek):
    osszes = 0
    eddig = 0
    for kezdet, veg in sorted(kiesesek):
        if veg > eddig:
            osszes += veg - max(kezdet, eddig)
        eddig = veg
    return osszes
