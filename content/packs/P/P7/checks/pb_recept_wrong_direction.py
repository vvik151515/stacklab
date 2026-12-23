recept = ["tojás", "liszt", "cukor", "tojás", "vaj"]
otthon = ["cukor", "só", "vaj"]
hianyzik = sorted(set(otthon).difference(recept))
if hianyzik:
    print("Venni kell:", ", ".join(hianyzik))
else:
    print("Minden megvan.")
