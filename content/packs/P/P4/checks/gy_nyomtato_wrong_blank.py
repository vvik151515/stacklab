darab = 0
szeles = 0
while True:
    sor = input("> ")
    if sor == "." or sor == "":
        break
    darab += 1
    if len(sor) > 32:
        szeles += 1
        print(f"{darab}. sor: {len(sor) - 32} karakter lelóg")
print(f"{darab} sor, ebből {szeles} túl széles")
