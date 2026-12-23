resztvevok = 26
ferohely = 4
asztalok = round(resztvevok / ferohely + 0.4)
print("Asztalok:", asztalok)
print("Üres székek:", asztalok * ferohely - resztvevok)
