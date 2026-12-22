mentes_gb = 250
savszel_mbit = 100
masodperc = mentes_gb * 1000 ** 3 // (savszel_mbit * 1000 ** 2)
ora = masodperc // 3600
perc = masodperc % 3600 // 60
print(ora, "óra", perc, "perc")
