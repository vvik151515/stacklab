def centben(szoveg):
    reszek = szoveg.split(".")
    if len(reszek) == 1:
        reszek.append("00")
    if len(reszek) != 2:
        return None
    euro, cent = reszek
    if not euro.isdecimal() or not cent.isdecimal() or len(cent) > 2:
        return None
    if len(cent) == 1:
        cent += "0"
    return int(float(szoveg) * 100)


def vegosszeg(tetelek):
    osszeg = 0
    for tetel in tetelek:
        cent = centben(tetel)
        if cent is None:
            return None
        osszeg += cent
    return f"{osszeg // 100}.{osszeg % 100:02}"
