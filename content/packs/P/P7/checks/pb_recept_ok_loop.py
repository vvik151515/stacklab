recept = ["tojás", "liszt", "cukor", "tojás", "vaj"]
otthon = ["cukor", "só", "vaj"]
hianyzik = []
for dolog in sorted(recept):
    if dolog not in otthon and dolog not in hianyzik:
        hianyzik.append(dolog)
if len(hianyzik) == 0:
    print("Minden megvan.")
else:
    print("Venni kell: " + ", ".join(hianyzik))
