nyers = input("Gépnév: ")
nev = nyers.strip().lower()
pont = 5
rovid = nev[:pont]
tartomany = nev[pont + 1:]
print(f"Rövid név: {rovid}")
print(f"Tartomány: {tartomany}")
