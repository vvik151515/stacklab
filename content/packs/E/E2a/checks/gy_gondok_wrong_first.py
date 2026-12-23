def gondok(jelszo, nev):
    lista = []
    if len(jelszo) < 12:
        lista.append("legalább 12 karakter kell")
    elif not any(jel.isdecimal() for jel in jelszo):
        lista.append("legyen benne számjegy")
    elif jelszo.isdecimal():
        lista.append("ne csak számjegyből álljon")
    elif nev.lower() in jelszo.lower():
        lista.append("ne legyen benne a neved")
    return lista


print(gondok("anna1", "Anna"))
