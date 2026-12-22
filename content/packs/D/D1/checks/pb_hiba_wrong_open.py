def hol_a_baj(uzenet):
    if "file" in uzenet and "script" not in uzenet:
        return "útvonal"
    if "is not recognized" in uzenet:
        return "parancs"
    if "file" in uzenet:
        return "útvonal"
    return "útvonal"


print(hol_a_baj("pyton : The term 'pyton' is not recognized as the name of a cmdlet"))
print(hol_a_baj("SyntaxError: '(' was never closed"))
