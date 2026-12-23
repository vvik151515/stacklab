def kettes(szam):
    eredmeny = ""
    while szam > 0:
        eredmeny += str(szam % 2)
        szam //= 2
    return eredmeny[::-1]
