fok = None
while fok is None:
    valasz = input("Hány fok van? ")
    try:
        fok = int(valasz)
    except ValueError:
        print("Egész számot kérek.")
print(f"Mért érték: {fok} fok")
