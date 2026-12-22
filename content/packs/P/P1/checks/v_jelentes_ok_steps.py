meret = 2 * 1000 ** 4
foglalt = 1_530_000_000_000
napi = 9000000000
szabad = meret - foglalt
szazalek = foglalt / meret * 100
szabad_gib = szabad / 1024 ** 3
napok = int(szabad / napi)
marad = szabad % napi
orak = marad / napi * 24
print("Foglaltság:", round(szazalek, 1), "%")
print("Szabad:", round(szabad_gib, 1), "GiB")
print("Elég még:", napok, "teljes napig, utána kb.", round(orak, 1), "óráig")
