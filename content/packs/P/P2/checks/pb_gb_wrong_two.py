valasz = input("Lemez mérete: ")
meret = int(valasz.replace("GB", "").replace("gb", "").strip())
print(f"A fele: {meret / 2} GB")
