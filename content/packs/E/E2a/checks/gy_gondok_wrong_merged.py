def gondok(jelszo, nev):
    lista = []
    if len(jelszo) < 12:
        lista.append("legalább 12 karakter kell")
    if not any(jel.isdecimal() for jel in jelszo) or jelszo.isdecimal():
        lista.append("legyen benne számjegy")
    if jelszo.isdecimal():
        lista.append("ne csak számjegyből álljon")
    if nev.lower() in jelszo.lower():
        lista.append("ne legyen benne a neved")
    return lista


print(gondok("anna1", "Anna"))
