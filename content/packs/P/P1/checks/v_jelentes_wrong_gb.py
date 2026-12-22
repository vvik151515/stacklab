meret = 2000000000000
foglalt = 1530000000000
napi = 9000000000
szabad = meret - foglalt
szazalek = foglalt / meret * 100
szabad_gib = szabad / 1000 ** 3
napok = szabad // napi
marad = szabad % napi
orak = marad / napi * 24
print("Foglaltság:", round(szazalek, 1), "%")
print("Szabad:", round(szabad_gib, 1), "GiB")
print("Elég még:", napok, "teljes napig, utána kb.", round(orak, 1), "óráig")
