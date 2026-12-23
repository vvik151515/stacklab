kiadasok = [("élelmiszer", 12400), ("mozi", 3200), ("utazás", 9500), ("élelmiszer", 5800), ("mozi", 2900)]
osszeg = {}
for kategoria, ar in kiadasok:
    osszeg[kategoria] = osszeg.get(kategoria, 0) + ar
for kategoria, ar in sorted(osszeg.items(), key=lambda par: (par[1], par[0]), reverse=True):
    print(f"{kategoria}: {ar} Ft")
