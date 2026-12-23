keszlet = {}
with open("keszlet.txt", encoding="utf-8") as f:
    for sor in f:
        raktar, darab = sor.rstrip("\n").split(";")
        keszlet[raktar] = keszlet.get(raktar, 0) + int(darab)
for raktar in sorted(keszlet):
    print(f"{raktar}: {keszlet[raktar]}")
print("Összesen:", keszlet.get("Győr", 0) + keszlet.get("Pécs", 0))
