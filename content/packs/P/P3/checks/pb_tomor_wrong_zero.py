valasz_sz = input("Válaszidő (ms): ").strip()
valasz = int(valasz_sz) if valasz_sz.isdecimal() else 0
if valasz == 0:
    print(f"Hibás adat: {valasz_sz}")
else:
    print(f"Válaszidő: {valasz} ms")
