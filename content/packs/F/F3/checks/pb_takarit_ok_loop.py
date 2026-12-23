def takarit(szoveg):
    kesz = ""
    for karakter in szoveg:
        if karakter == "\u00a0":
            kesz += " "
        elif karakter not in "\u200b\u00ad\ufeff":
            kesz += karakter
    return kesz
