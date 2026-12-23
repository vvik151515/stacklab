nap = int(input("Hányadik nap? "))
if nap == 0:
    print("Hibás sorszám.")
elif nap % 7 == 0:
    print("Teljes mentés.")
else:
    print(f"Változások mentése, {7 - nap % 7} nap a teljes mentésig.")
