mentes_gb = 1000 // 4
savszel_mbit = 100
bitek = mentes_gb * 1000 ** 3 * 8
bit_per_mp = savszel_mbit * 1000 ** 2
masodperc = bitek // bit_per_mp
ora = masodperc // 3600
perc = masodperc % 3600 // 60
print(ora, "óra", perc, "perc")
