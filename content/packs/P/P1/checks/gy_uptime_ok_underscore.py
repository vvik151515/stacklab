masodperc = 200_000
nap = masodperc // 86400
maradek = masodperc % 86400
ora = maradek // 3600
maradek = maradek % 3600
perc = maradek // 60
mp = maradek % 60
print(nap, "nap", ora, "óra", perc, "perc", mp, "másodperc")
