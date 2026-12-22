KOR = 2**32

def ip_cim(szam):
    """Pontozott cím; az előjeles és az előjel nélküli alak is jó."""
    szam = abs(szam)
    return ".".join([str((szam >> eltolas) & 255) for eltolas in (24, 16, 8, 0)])

def naplo_szam(cim):
    """Ahogy a régi rendszer kiírja: előjeles 32 bites szám."""
    szam = 0
    for resz in cim.split("."):
        szam = szam << 8 | int(resz)
    return szam - KOR if szam >= 2**31 else szam

for szam in (-1062731519, 3232235777, 167772161):
    print(f"{szam:>12} -> {ip_cim(szam)}")
for cim in ("192.168.1.1", "10.0.0.1", "127.255.255.255", "128.0.0.0"):
    print(f"{cim:>15} -> {naplo_szam(cim)}")
