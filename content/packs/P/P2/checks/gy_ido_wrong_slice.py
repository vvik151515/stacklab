ido = input("Időpont (ÓÓ:PP:MM): ").strip()
ora = int(ido[:2])
perc = int(ido[2:4].replace(":", ""))
mp = int(ido[6:8])
eltelt = ora * 3600 + perc * 60 + mp
hatra = 86400 - eltelt
print(f"{eltelt} másodperc telt el éjfél óta, {hatra} van hátra.")
