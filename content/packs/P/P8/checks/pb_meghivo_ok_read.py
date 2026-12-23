from pathlib import Path

for nev in Path("vendegek.txt").read_text(encoding="utf-8").splitlines():
    print("Kedves " + nev + "!")
