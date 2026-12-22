nyers = input("Gépnév: ")
nev = nyers.strip().lower()
if "." in nev:
    pont = nev.find(".")
    rovid = nev[:pont]
    tartomany = nev[pont + 1:]
    print(f"Rövid név: {rovid}")
    print(f"Tartomány: {tartomany}")
else:
    rovid = nev
    tartomany = "(nincs)"
