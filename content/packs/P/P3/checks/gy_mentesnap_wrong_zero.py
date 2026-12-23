nap_sz = input("Hányadik nap? ").strip()
if not nap_sz.isdecimal():
    print("Hibás sorszám.")
elif int(nap_sz) % 7 == 0:
    print("Teljes mentés.")
else:
    print(f"Változások mentése, {7 - int(nap_sz) % 7} nap a teljes mentésig.")
