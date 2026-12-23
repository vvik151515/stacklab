szazalek = 96
eles = True
if szazalek < 80:
    allapot = "OK"
elif szazalek < 90:
    allapot = "FIGYELEM"
elif szazalek < 95:
    allapot = "KRITIKUS"
else:
    allapot = "MEGTELT"
print(allapot)
if eles and szazalek >= 80:
    print("Hívd az ügyeletest!")
