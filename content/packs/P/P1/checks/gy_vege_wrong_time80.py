mentes_gb = 250
savszel_mbit = 100
indul_ora = 22
hasznalhato = 80
masodperc = mentes_gb * 8000 // savszel_mbit * hasznalhato // 100
print("Vége:", (indul_ora + masodperc // 3600) % 24, "óra", masodperc % 3600 // 60, "perc")
