nyers = input("Gépnév: ")
nev = nyers.strip().lower()
pont = nev.find(".")
rovid = nev[:pont]
tartomany = nev[pont:]
print(f"Rövid név: {rovid}")
print(f"Tartomány: {tartomany}")
