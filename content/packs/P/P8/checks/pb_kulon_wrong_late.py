def leghosszabb(sorok):
    eddigi = ""
    for sor in sorok:
        if len(sor) > len(eddigi):
            eddigi = sor
    eddigi = eddigi.rstrip("\n")
    return eddigi


with open("vers.txt", encoding="utf-8") as f:
    print(leghosszabb(f))
