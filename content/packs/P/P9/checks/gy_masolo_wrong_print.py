from pathlib import Path

nevek = Path("lista.txt").read_text(encoding="utf-8").split()
Path("mentes").mkdir(exist_ok=True)
hianyzik = 0
for nev in nevek:
    try:
        adat = (Path("forras") / nev).read_bytes()
        (Path("mentes") / nev).write_bytes(adat)
    except FileNotFoundError:
        print("Hiányzik:", nev)
        hianyzik += 1
if hianyzik:
    print(f"{hianyzik} fájl nem készült el.")
else:
    print(f"Elmentve: {len(nevek)} fájl")
