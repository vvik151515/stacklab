from pathlib import Path

terv = []
for ut in Path("kepek").iterdir():
    if "IMG_" in ut.name and ut.suffix == ".jpg":
        terv.append((f"tura_{ut.stem.split('_')[-1].zfill(3)}.jpg", ut.name))
for uj, regi in sorted(terv):
    print(f"{regi} -> {uj}")
