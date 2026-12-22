def csomagol(homerseklet, para, riasztas):
    """16 bites szám a három adatból."""
    return (homerseklet & 0xFF) << 8 | para << 1 | int(riasztas)


def kibont(csomag):
    """(hőmérséklet, páratartalom, riasztás)"""
    homerseklet = csomag >> 8
    if homerseklet >= 128:
        homerseklet -= 256
    return homerseklet, (csomag >> 1) & 0x7F, csomag & 1


csomag = csomagol(-5, 40, True)
print(f"{csomag:016b} = {csomag}")
print(kibont(csomag))
