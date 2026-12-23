legjobb = 1000
rosszak = 0
with open("idok.txt", encoding="utf-8") as f:
    try:
        for sor in f:
            ido = int(sor)
            if ido < legjobb:
                legjobb = ido
    except ValueError:
        rosszak += 1
print("Legjobb idő:", legjobb)
print("Kihagyott sorok:", rosszak)
