valasz = input("Lemez mérete: ")
meret = int(valasz.lower().replace("gb", "").strip())
print(f"A fele: {meret / 2} GB")
