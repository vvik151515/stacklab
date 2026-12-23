from pathlib import Path

terv = []
for ut in Path("kepek").glob("IMG_*.jpg"):
    terv.append((f"tura_{ut.stem[4:].zfill(3)}.jpg", ut))
for uj, ut in sorted(terv):
    print(f"{ut.name} -> {uj}")
    ut.rename(ut.with_name(uj))
