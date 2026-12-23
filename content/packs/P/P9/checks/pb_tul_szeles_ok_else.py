idok = []
rosszak = 0
with open("idok.txt", encoding="utf-8") as f:
    for sor in f:
        try:
            idok.append(int(sor))
        except ValueError:
            rosszak += 1
print("Legjobb idő:", min(idok))
print("Kihagyott sorok:", rosszak)
