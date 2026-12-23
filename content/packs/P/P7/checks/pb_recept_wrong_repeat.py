recept = ["tojás", "liszt", "cukor", "tojás", "vaj"]
otthon = ["cukor", "só", "vaj"]
hianyzik = sorted([d for d in recept if d not in otthon])
if hianyzik:
    print("Venni kell:", ", ".join(hianyzik))
else:
    print("Minden megvan.")
