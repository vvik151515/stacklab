def ervenyes_szam(szoveg):
    """Igaz, ha a szöveg 0 és 255 közötti szám, fölösleges kezdő nulla nélkül."""
    if not szoveg.isdecimal():
        return False
    if len(szoveg) > 1 and szoveg.startswith("0"):
        return False
    return int(szoveg) <= 255


def ervenyes_ipv4(cim):
    """Igaz, ha a cim szabályos IPv4-cím."""
    resz = ""
    pontok = 0
    for karakter in cim:
        if karakter == ".":
            if not ervenyes_szam(resz):
                return False
            pontok += 1
            resz = ""
        else:
            resz += karakter
    return pontok == 3 and ervenyes_szam(resz)


print(ervenyes_ipv4("192.168.0.1"))
print(ervenyes_ipv4("192.168.0.256"))
