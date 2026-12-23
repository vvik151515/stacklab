bemenet = input("Port: ").strip().lower()
port_sz = bemenet
protokoll = "tcp"
if "/" in bemenet:
    per = bemenet.find("/")
    port_sz = bemenet[:per]
    protokoll = bemenet[per + 1:]
if not port_sz.isdecimal():
    print("Kategória: érvénytelen")
elif int(port_sz) <= 1023:
    print(f"Kategória: rendszerport ({protokoll})")
elif int(port_sz) <= 49151:
    print(f"Kategória: regisztrált port ({protokoll})")
elif int(port_sz) <= 65535:
    print(f"Kategória: dinamikus port ({protokoll})")
else:
    print("Kategória: érvénytelen")
