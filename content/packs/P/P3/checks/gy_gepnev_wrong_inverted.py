nyers = input("Gépnév: ")
nev = nyers.strip().lower()
if "." not in nev:
    pont = nev.find(".")
    rovid = nev[:pont]
    tartomany = nev[pont + 1:]
else:
    rovid = nev
    tartomany = "(nincs)"
print(f"Rövid név: {rovid}")
print(f"Tartomány: {tartomany}")
