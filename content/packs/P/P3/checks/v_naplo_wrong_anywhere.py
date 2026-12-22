sor = input("Naplósor: ").strip()
szint_vege = sor.find(" ", 20)
szint = sor[20:szint_vege]
uzenet = sor[szint_vege + 1:]
if not sor:
    print("Üres sor, nincs teendő.")
elif " ERROR " in sor or " CRITICAL " in sor:
    print(f"RIASZTÁS {sor[11:19]}: {sor[20:]}")
elif " WARN " in sor and "disk" in sor.lower():
    print(f"FIGYELEM {sor[11:19]}: {sor[20:]}")
else:
    print("Rendben, nincs teendő.")
