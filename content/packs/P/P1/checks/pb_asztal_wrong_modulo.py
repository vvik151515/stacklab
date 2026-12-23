resztvevok = 26
ferohely = 4
asztalok = (resztvevok + ferohely - 1) // ferohely
print("Asztalok:", asztalok)
print("Üres székek:", resztvevok % ferohely)
