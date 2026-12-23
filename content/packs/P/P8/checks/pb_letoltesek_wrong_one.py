from pathlib import Path

darab = {}
for ut in Path("letoltesek").iterdir():
    veg = ut.suffix.lower()
    darab[veg] = 1
for veg in sorted(darab):
    print(f"{veg}: {darab[veg]}")
