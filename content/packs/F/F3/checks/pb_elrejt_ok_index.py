KIS = "abcdefghijklmnopqrstuvwxyz"
NAGY = KIS.upper()


def elrejt(szoveg, lepes):
    eredmeny = ""
    for karakter in szoveg:
        for abc in (KIS, NAGY):
            if karakter in abc:
                karakter = abc[(abc.index(karakter) + lepes) % len(abc)]
                break
        eredmeny += karakter
    return eredmeny
