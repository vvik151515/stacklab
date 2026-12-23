def leghosszabb(sorok):
    return max([sor.rstrip("\n") for sor in sorok], key=len, default="")


with open("vers.txt", encoding="utf-8") as f:
    print(leghosszabb(f))
