def elrejt(szoveg, lepes):
    eredmeny = ""
    for karakter in szoveg:
        for elso in (ord("a"), ord("A")):
            if elso <= ord(karakter) < elso + 26:
                eredmeny += chr(elso + (ord(karakter) - elso + lepes) % 26)
    return eredmeny
