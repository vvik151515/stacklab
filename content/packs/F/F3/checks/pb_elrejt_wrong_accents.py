def elrejt(szoveg, lepes):
    eredmeny = ""
    for karakter in szoveg:
        if karakter.isalpha():
            elso = ord("A") if karakter.isupper() else ord("a")
            karakter = chr(elso + (ord(karakter) - elso + lepes) % 26)
        eredmeny += karakter
    return eredmeny
