meret = input("A lemez mérete (GB): ")
foglalt = input("Foglalt hely (GB): ")
szazalek = foglalt / meret * 100
print(f"Foglaltság: {szazalek:.1f}%")
