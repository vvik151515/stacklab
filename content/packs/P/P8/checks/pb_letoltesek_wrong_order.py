from pathlib import Path

darab = {}
for ut in Path("letoltesek").iterdir():
    veg = ut.suffix.lower()
    darab[veg] = darab.get(veg, 0) + 1
for veg in darab:
    print(f"{veg}: {darab[veg]}")
