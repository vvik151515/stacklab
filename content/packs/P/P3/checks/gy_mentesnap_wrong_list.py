nap_sz = input("Hányadik nap? ").strip()
if not nap_sz.isdecimal() or int(nap_sz) == 0:
    print("Hibás sorszám.")
elif int(nap_sz) == 7 or int(nap_sz) == 14 or int(nap_sz) == 21:
    print("Teljes mentés.")
else:
    print(f"Változások mentése, {7 - int(nap_sz) % 7} nap a teljes mentésig.")
