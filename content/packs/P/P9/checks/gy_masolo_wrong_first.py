from pathlib import Path

nevek = Path("lista.txt").read_text(encoding="utf-8").split()
Path("mentes").mkdir(exist_ok=True)
try:
    for nev in nevek:
        adat = (Path("forras") / nev).read_bytes()
        (Path("mentes") / nev).write_bytes(adat)
except FileNotFoundError:
    print("Hiányzik:", nev)
    raise SystemExit("1 fájl nem készült el.")
print(f"Elmentve: {len(nevek)} fájl")
