def elrejt(szoveg, lepes):
    eredmeny = ""
    for karakter in szoveg.lower():
        if "a" <= karakter <= "z":
            karakter = chr(ord("a") + (ord(karakter) - ord("a") + lepes) % 26)
        eredmeny += karakter
    return eredmeny
