rendelesek = ["margherita", "sonkás", "margherita", "gombás", "sonkás", "margherita"]
darab = {}
for pizza in rendelesek:
    darab[pizza] = 1
for pizza, db in darab.items():
    print(f"{pizza}: {db}")
