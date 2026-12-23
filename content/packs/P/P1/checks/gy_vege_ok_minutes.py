mentes_gb = 250
savszel_mbit = 100
indul_ora = 22
hasznalhato = 80
masodperc = mentes_gb * 8000 * 100 // (savszel_mbit * hasznalhato)
percek = indul_ora * 60 + masodperc // 60
print("Vége:", percek // 60 % 24, "óra", percek % 60, "perc")
