valasz = " 3,5 GB "
meret = valasz.replace(",", ".")
meret = meret.strip()
meret = float(meret[:-3])
print("Kétszerese:", meret * 2, "GB")
