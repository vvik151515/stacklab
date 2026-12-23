from pathlib import Path

for ut in sorted(Path("kepek").glob("IMG_*.jpg")):
    print(f"{ut.name} -> tura_{ut.stem.removeprefix('IMG_').zfill(3)}.jpg")
