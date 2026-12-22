def ervenyes_szam(szoveg):
    if not szoveg.isdecimal():
        return False
    if len(szoveg) > 1 and szoveg.startswith("0"):
        return False
    return int(szoveg) <= 255


def ervenyes_ipv4(cim):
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
    return ervenyes_szam(resz)


print(ervenyes_ipv4("192.168.0.1"))
print(ervenyes_ipv4("192.168.0.256"))
