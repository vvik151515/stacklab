from pathlib import Path

darab = {}
for ut in Path("letoltesek").iterdir():
    veg = ut.suffix
    darab[veg] = darab.get(veg, 0) + 1
for veg in sorted(darab):
    print(f"{veg}: {darab[veg]}")
