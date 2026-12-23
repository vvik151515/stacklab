nap_sz = input("Hányadik nap? ").strip()
nap = int(nap_sz) if nap_sz.isdecimal() else 0
kovetkezo = (nap // 7 + 1) * 7
if nap == 0:
    print("Hibás sorszám.")
elif kovetkezo - nap == 7:
    print("Teljes mentés.")
else:
    print(f"Változások mentése, {kovetkezo - nap} nap a teljes mentésig.")
