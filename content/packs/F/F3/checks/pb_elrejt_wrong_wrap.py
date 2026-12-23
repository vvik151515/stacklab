def elrejt(szoveg, lepes):
    eredmeny = ""
    for karakter in szoveg:
        if "a" <= karakter <= "z" or "A" <= karakter <= "Z":
            karakter = chr(ord(karakter) + lepes)
        eredmeny += karakter
    return eredmeny
