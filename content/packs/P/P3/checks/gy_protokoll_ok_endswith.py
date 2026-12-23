bemenet = input("Port: ").strip().lower()
protokoll = "tcp"
port_sz = bemenet
if bemenet.endswith("/udp"):
    protokoll = "udp"
    port_sz = bemenet[:-4]
elif bemenet.endswith("/tcp"):
    port_sz = bemenet[:-4]
port = int(port_sz) if port_sz.isdecimal() else -1
if 0 <= port <= 1023:
    print(f"Kategória: rendszerport ({protokoll})")
elif 1024 <= port <= 49151:
    print(f"Kategória: regisztrált port ({protokoll})")
elif 49152 <= port <= 65535:
    print(f"Kategória: dinamikus port ({protokoll})")
else:
    print("Kategória: érvénytelen")
