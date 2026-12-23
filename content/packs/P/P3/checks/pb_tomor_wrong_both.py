valasz_sz = input("Válaszidő (ms): ").strip()
valasz = int(valasz_sz) if valasz_sz.isdecimal() else 0
if not valasz_sz.isdecimal():
    print(f"Hibás adat: {valasz_sz}")
print(f"Válaszidő: {valasz} ms")
