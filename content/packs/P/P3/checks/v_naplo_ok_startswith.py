sor = input("Naplósor: ").strip()
szint_vege = sor.find(" ", 20)
szint = sor[20:szint_vege]
uzenet = sor[szint_vege + 1:]
if not sor:
    print("Üres sor, nincs teendő.")
elif sor[20:].startswith("ERROR ") or sor[20:].startswith("CRITICAL "):
    print(f"RIASZTÁS {sor[11:19]}: {sor[20:]}")
elif szint == "WARN" and "disk" in uzenet.lower():
    print(f"FIGYELEM {sor[11:19]}: {sor[20:]}")
else:
    print("Rendben, nincs teendő.")
