nyers = input("Gépnév: ")
nev = nyers
nev.strip().lower()
pont = nev.find(".")
rovid = nev[:pont]
tartomany = nev[pont + 1:]
print(f"Rövid név: {rovid}")
print(f"Tartomány: {tartomany}")
