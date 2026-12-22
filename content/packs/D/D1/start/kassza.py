PROGRAM = """arak = [450, 690, 800]
osszeg = 0
for ar in arak:
    osszeg += ar
print(f"Összesen: {penz} Ft")
"""
folder.write(
    "README.md",
    """
# Büfé kassza

Összeadja egy vásárlás tételeit.

Indítás ebből a mappából: `python kassza.py`
""",
)
place = folder.path / "program fajlok"
place.mkdir()
(place / "kassza.py.txt").write_bytes(PROGRAM.encode("cp1250"))
