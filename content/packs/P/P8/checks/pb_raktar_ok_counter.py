from collections import Counter

keszlet = Counter()
osszes = 0
with open("keszlet.txt", encoding="utf-8") as f:
    for sor in f:
        raktar, darab = sor.strip().split(";")
        keszlet[raktar] += int(darab)
        osszes += int(darab)
for raktar, darab in sorted(keszlet.items()):
    print(f"{raktar}: {darab}")
print(f"Összesen: {osszes}")
