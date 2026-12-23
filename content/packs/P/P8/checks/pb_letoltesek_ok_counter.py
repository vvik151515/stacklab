import collections
from pathlib import Path

darab = collections.Counter([ut.suffix.lower() for ut in Path("letoltesek").glob("*")])
for veg, db in sorted(darab.items()):
    print(f"{veg}: {db}")
