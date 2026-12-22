import math

FEJMOZGAS_S = 0.008
FOLYAMATOS_MB_S = 50
BLOKK = 4096

def koltozes(darab, meret, mbit, egyben=False):
    """A lépések ideje másodpercben; egyszerre folynak, ezért a leghosszabb számít."""
    tartalom = darab * meret
    if egyben:
        olvasas = FEJMOZGAS_S + tartalom / (FOLYAMATOS_MB_S * 1000**2)
    else:
        olvasas = darab * FEJMOZGAS_S
    return {"lemez": olvasas, "hálózat": tartalom / (mbit * 1000**2)}

darab, meret = 2000000, 2000
foglalt = darab * math.ceil(meret / BLOKK) * BLOKK
print(f"Tartalom: {darab * meret / 1000**3:.1f} GB, a lemezen: {foglalt / 1000**3:.1f} GB")
for nev, mbit, egyben in [("ma", 100, False), ("1 Gbit/s", 1000, False), ("egy fájlban", 100, True)]:
    lepesek = koltozes(darab, meret, mbit, egyben)
    szuk = max(lepesek, key=lambda lepes: lepesek[lepes])
    print(f"{nev:<12} lemez {lepesek['lemez']:>7.0f} s, hálózat {lepesek['hálózat']:>4.0f} s -> {szuk}: {lepesek[szuk] / 60:.1f} perc")
