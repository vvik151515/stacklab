nev = input("Szerver: ").strip().upper()
meret = int(input("Lemez (GB): ").replace("GB", "").strip())
foglalt = int(input("Foglalt (GB): ").replace("GB", "").strip())
szazalek = round(foglalt / meret * 100)
szabad_gib = (meret - foglalt) * 1000 ** 3 / 1024 ** 3
print()
print(f"{'Szerver:':<12}{nev}")
print(f"{'Foglaltság:':<12}{szazalek:.1f}%")
print(f"{'Szabad:':<12}{szabad_gib:.2f} GiB")
