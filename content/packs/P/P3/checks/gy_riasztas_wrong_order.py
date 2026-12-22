szazalek = int(input("Foglaltság (%): "))
if szazalek >= 80:
    allapot = "FIGYELEM"
elif szazalek >= 90:
    allapot = "KRITIKUS"
else:
    allapot = "OK"
print(f"Állapot: {allapot}")
if allapot == "FIGYELEM" or allapot == "KRITIKUS":
    print("Értesítés küldése az ügyeletesnek.")
