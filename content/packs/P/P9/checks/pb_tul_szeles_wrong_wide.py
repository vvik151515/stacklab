legjobb = 1000
rosszak = 0
with open("idok.txt", encoding="utf-8") as f:
    for sor in f:
        try:
            ido = int(sor)
            if ido < legjobb:
                legjobb = ido
        except Exception:
            rosszak += 1
print("Legjobb idő:", legjobb)
print("Kihagyott sorok:", rosszak)
