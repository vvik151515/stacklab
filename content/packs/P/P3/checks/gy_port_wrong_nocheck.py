port_sz = input("Port: ").strip()
port = int(port_sz)
if port <= 1023:
    kategoria = "rendszerport"
elif port <= 49151:
    kategoria = "regisztrált port"
elif port <= 65535:
    kategoria = "dinamikus port"
else:
    kategoria = "érvénytelen"
print(f"Kategória: {kategoria}")
