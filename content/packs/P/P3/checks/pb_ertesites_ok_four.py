sulyos = False
munkaido = False
if sulyos and munkaido:
    modja = "telefon"
elif sulyos and not munkaido:
    modja = "telefon"
elif not sulyos and munkaido:
    modja = "e-mail"
else:
    modja = "reggeli lista"
print(modja)
