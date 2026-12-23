kiadasok = [("élelmiszer", 12400), ("mozi", 3200), ("utazás", 9500), ("élelmiszer", 5800), ("mozi", 2900)]
csoport = {}
for kategoria, ar in kiadasok:
    csoport.setdefault(kategoria, []).append(ar)
for kategoria in sorted(csoport, key=lambda k: (-sum(csoport[k]), k)):
    print(f"{kategoria}: {sum(csoport[kategoria])} Ft")
