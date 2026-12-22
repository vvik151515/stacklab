def ido(masodperc):
    perc, mp = divmod(masodperc, 60)
    return f"{perc}:{mp}"


print(ido(200))
print(ido(185))
