meret = 2000000000000
foglalt = 1530000000000
napi = 9000000000
szabad = meret - foglalt
szazalek = foglalt / meret * 100
szabad_gib = szabad / 1024 ** 3
napok = szabad // napi
orak = szabad % napi / napi * 24
print(round(szazalek, 1), round(szabad_gib, 1), napok, round(orak, 1))
