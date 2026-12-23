sulyos = False
munkaido = False
if sulyos and munkaido:
    modja = "telefon"
elif munkaido:
    modja = "e-mail"
else:
    modja = "reggeli lista"
print(modja)
