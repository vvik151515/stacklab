darab = 0
percek = 0
masodpercek = 0
while True:
    sor = input("Kilométer ideje (üres: vége): ").strip()
    if sor == "":
        break
    jel = sor.find(":")
    percek += int(sor[:jel])
    masodpercek += int(sor[jel + 1 :])
    darab += 1
print(f"{darab} km, összesen {percek // 60}:{percek % 60:02d}:{masodpercek % 60:02d}")
