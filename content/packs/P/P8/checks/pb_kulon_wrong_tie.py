def leghosszabb(sorok):
    eddigi = ""
    for sor in sorok:
        sor = sor.rstrip("\n")
        if len(sor) >= len(eddigi):
            eddigi = sor
    return eddigi


with open("vers.txt", encoding="utf-8") as f:
    print(leghosszabb(f))
