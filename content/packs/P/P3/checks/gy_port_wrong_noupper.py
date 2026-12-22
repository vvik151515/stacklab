port_sz = input("Port: ").strip()
if not port_sz.isdecimal():
    kategoria = "érvénytelen"
elif int(port_sz) <= 1023:
    kategoria = "rendszerport"
elif int(port_sz) <= 49151:
    kategoria = "regisztrált port"
else:
    kategoria = "dinamikus port"
print(f"Kategória: {kategoria}")
