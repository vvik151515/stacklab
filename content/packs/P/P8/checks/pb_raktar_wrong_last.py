keszlet = {}
with open("keszlet.txt", encoding="utf-8") as f:
    for sor in f:
        raktar, darab = sor.rstrip("\n").split(";")
        keszlet[raktar] = int(darab)
for raktar in sorted(keszlet):
    print(f"{raktar}: {keszlet[raktar]}")
print("Összesen:", sum(keszlet.values()))
