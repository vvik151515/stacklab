rendelesek = ["margherita", "sonkás", "margherita", "gombás", "sonkás", "margherita"]
darab = {}
for pizza in rendelesek:
    darab[pizza] = darab.get(pizza, 0) + 1
    print(f"{pizza}: {darab[pizza]}")
