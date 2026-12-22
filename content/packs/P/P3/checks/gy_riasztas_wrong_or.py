szazalek = int(input("Foglaltság (%): "))
if szazalek >= 90:
    allapot = "KRITIKUS"
elif szazalek >= 80:
    allapot = "FIGYELEM"
else:
    allapot = "OK"
print(f"Állapot: {allapot}")
if allapot == "FIGYELEM" or "KRITIKUS":
    print("Értesítés küldése az ügyeletesnek.")
