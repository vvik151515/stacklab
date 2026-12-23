darab = 0
while True:
    sor = input("> ").strip()
    if sor == "" or sor.startswith("#"):
        break
    darab += 1
print("Beállítások:", darab)
