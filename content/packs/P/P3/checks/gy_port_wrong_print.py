port_sz = input("Port: ").strip()
if not port_sz.isdecimal():
    kategoria = "érvénytelen"
elif int(port_sz) <= 1023:
    kategoria = "rendszerport"
elif int(port_sz) <= 49151:
    kategoria = "regisztrált port"
elif int(port_sz) <= 65535:
    kategoria = "dinamikus port"
else:
    kategoria = "érvénytelen"
print("Kategória: rendszerport")
