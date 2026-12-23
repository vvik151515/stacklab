from pathlib import Path

for ut in sorted(Path("kepek").glob("IMG_*.jpg"), key=lambda ut: int(ut.stem[4:])):
    print(f"{ut.name} -> {ut.name.replace('IMG', 'tura')}")
