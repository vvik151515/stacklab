import collections

darab = collections.Counter()
with open("kolcsonzesek.csv", encoding="utf-8") as f:
    for sor in f.read().splitlines()[1:]:
        darab[sor.split(",")[1]] += 1
for cim, db in darab.most_common(3):
    print(f"{cim}: {db}")
