def takarit(szoveg):
    for rejtett in "\u200b\u00ad\ufeff":
        szoveg = szoveg.replace(rejtett, "")
    return " ".join(szoveg.split())
