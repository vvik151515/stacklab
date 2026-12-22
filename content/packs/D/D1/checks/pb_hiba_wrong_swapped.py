def hol_a_baj(uzenet):
    if "is not recognized" in uzenet:
        return "útvonal"
    if "No such file or directory" in uzenet:
        return "parancs"
    return "program"


print(hol_a_baj("pyton : The term 'pyton' is not recognized as the name of a cmdlet"))
print(hol_a_baj("SyntaxError: '(' was never closed"))
