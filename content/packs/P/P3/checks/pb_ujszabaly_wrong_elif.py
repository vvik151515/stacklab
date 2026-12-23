szazalek = 96
eles = True
if szazalek >= 95:
    allapot = "MEGTELT"
elif szazalek >= 90:
    allapot = "KRITIKUS"
elif szazalek >= 80:
    allapot = "FIGYELEM"
elif eles:
    allapot = "Hívd az ügyeletest!"
else:
    allapot = "OK"
print(allapot)
