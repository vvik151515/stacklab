mentes_gb = 250
savszel_mbit = 100
masodperc = mentes_gb * 1024 ** 3 * 8 // (savszel_mbit * 1024 ** 2)
ora = masodperc // 3600
perc = masodperc % 3600 // 60
print(ora, "óra", perc, "perc")
