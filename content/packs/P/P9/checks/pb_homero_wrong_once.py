try:
    fok = int(input("Hány fok van? "))
except ValueError:
    print("Egész számot kérek.")
    fok = int(input("Hány fok van? "))
print(f"Mért érték: {fok} fok")
