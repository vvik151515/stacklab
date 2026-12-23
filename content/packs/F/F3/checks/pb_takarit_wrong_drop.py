def takarit(szoveg):
    for rejtett in "\u00a0\u200b\u00ad\ufeff":
        szoveg = szoveg.replace(rejtett, "")
    return szoveg
