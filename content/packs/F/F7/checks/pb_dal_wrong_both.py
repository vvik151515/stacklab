def ido(masodperc):
    perc, mp = divmod(masodperc, 60)
    return f"{str(perc).zfill(2)}:{str(mp).zfill(2)}"


print(ido(200))
print(ido(185))
