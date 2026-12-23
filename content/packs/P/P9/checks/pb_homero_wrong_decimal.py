valasz = input("Hány fok van? ")
while not valasz.isdecimal():
    print("Egész számot kérek.")
    valasz = input("Hány fok van? ")
print(f"Mért érték: {int(valasz)} fok")
