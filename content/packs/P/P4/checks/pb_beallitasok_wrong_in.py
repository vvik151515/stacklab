darab = 0
while True:
    sor = input("> ").strip()
    if sor == "":
        break
    if "#" in sor:
        continue
    darab += 1
print("Beállítások:", darab)
