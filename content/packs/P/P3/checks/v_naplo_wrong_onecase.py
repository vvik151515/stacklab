sor = input("Naplósor: ").strip()
szint_vege = sor.find(" ", 20)
szint = sor[20:szint_vege]
uzenet = sor[szint_vege + 1:]
if not sor:
    print("Üres sor, nincs teendő.")
elif szint == "ERROR" or szint == "CRITICAL":
    print(f"RIASZTÁS {sor[11:19]}: {sor[20:]}")
elif szint == "WARN" and "disk" in uzenet.replace("Disk", "disk"):
    print(f"FIGYELEM {sor[11:19]}: {sor[20:]}")
else:
    print("Rendben, nincs teendő.")
