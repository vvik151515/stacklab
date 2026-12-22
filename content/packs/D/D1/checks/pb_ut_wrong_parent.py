def hova(itt, ut):
    mappak = itt.split("/")
    for resz in ut.split("/"):
        if resz not in (".", ".."):
            mappak.append(resz)
    return "/".join(mappak)


print(hova("tanulas/tura", "../zene"))
print(hova("tanulas/tura", "./regi"))
