cimke = input("Címke: ").strip().lower()
engedelyezett = "abcdefghijklmnopqrstuvwxyz0123456789-"
ervenyes = False
if cimke == "":
    print("Érvénytelen címke: üres")
elif len(cimke) > 63:
    print("Érvénytelen címke: túl hosszú")
elif cimke.startswith("-") or cimke.endswith("-"):
    print("Érvénytelen címke: kötőjellel kezdődik vagy végződik")
else:
    for karakter in cimke:
        if karakter not in engedelyezett:
            print(f"Érvénytelen címke: tiltott karakter: {karakter!r}")
            break
        else:
            ervenyes = True
    if ervenyes:
        print("Érvényes címke.")
