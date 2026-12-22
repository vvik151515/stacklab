meret = input("A lemez mérete (GB): ")
foglalt = input("Foglalt hely (GB): ")
szazalek = int(foglalt) / int(meret) * 100
print(f"Foglaltság: {szazalek:.1}%")
