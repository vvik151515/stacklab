szazalek = 96
eles = True
if szazalek >= 90:
    allapot = "KRITIKUS"
elif szazalek >= 95:
    allapot = "MEGTELT"
elif szazalek >= 80:
    allapot = "FIGYELEM"
else:
    allapot = "OK"
print(allapot)
if eles and allapot != "OK":
    print("Hívd az ügyeletest!")
