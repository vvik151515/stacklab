def jogok(mod):
    """'754' -> 'rwxr-xr--'"""
    eredmeny = ""
    for jegy in mod:
        ertek = int(jegy)
        eredmeny += "r" if ertek and 4 else "-"
        eredmeny += "w" if ertek and 2 else "-"
        eredmeny += "x" if ertek and 1 else "-"
    return eredmeny


def barki_irhatja(mod):
    """Igaz, ha a tulajdonoson és a csoporton kívül mások is írhatják."""
    return int(mod, 8) & 2 != 0


for mod in ("754", "640", "666", "777"):
    print(mod, jogok(mod), "bárki írhatja" if barki_irhatja(mod) else "")
