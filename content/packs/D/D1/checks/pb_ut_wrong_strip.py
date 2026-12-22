def hova(itt, ut):
    mappak = itt.split("/")
    for resz in ut.replace("./", "").split("/"):
        if resz == "..":
            mappak.pop()
        elif resz != ".":
            mappak.append(resz)
    return "/".join(mappak)


print(hova("tanulas/tura", "../zene"))
print(hova("tanulas/tura", "./regi"))
