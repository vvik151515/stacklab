masodperc = 200000
nap = masodperc // 86400
ora = masodperc // 3600
maradek = masodperc % 3600
perc = maradek // 60
mp = maradek % 60
print(nap, "nap", ora, "óra", perc, "perc", mp, "másodperc")
