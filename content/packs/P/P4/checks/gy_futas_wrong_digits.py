darab = 0
osszes = 0
while True:
    sor = input("Kilométer ideje (üres: vége): ").strip()
    if sor == "":
        break
    jel = sor.find(":")
    osszes += int(sor[:jel]) * 60 + int(sor[jel + 1 :])
    darab += 1
print(f"{darab} km, összesen {osszes // 3600}:{osszes % 3600 // 60}:{osszes % 60}")
