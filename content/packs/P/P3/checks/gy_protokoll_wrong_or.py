bemenet = input("Port: ").strip().lower()
if "/" in bemenet:
    per = bemenet.find("/")
    port_sz = bemenet[:per]
    protokoll = bemenet[per + 1:]
else:
    port_sz = bemenet
    protokoll = "tcp"
if not port_sz.isdecimal() or protokoll != "tcp" or protokoll != "udp":
    kategoria = "érvénytelen"
elif int(port_sz) <= 1023:
    kategoria = "rendszerport"
elif int(port_sz) <= 49151:
    kategoria = "regisztrált port"
elif int(port_sz) <= 65535:
    kategoria = "dinamikus port"
else:
    kategoria = "érvénytelen"
if kategoria == "érvénytelen":
    print("Kategória: érvénytelen")
else:
    print(f"Kategória: {kategoria} ({protokoll})")
