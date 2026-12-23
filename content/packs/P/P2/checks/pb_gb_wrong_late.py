valasz = input("Lemez mérete: ")
meret = int(valasz.replace("GB", "").strip().upper())
print(f"A fele: {meret / 2} GB")
