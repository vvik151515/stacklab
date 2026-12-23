"""P8 pb-atkodol: cp1250-es fájlból UTF-8."""

# ruff: noqa: F821 - the check runner provides with_files


def _text(after, name):
    """A fájl tartalma a futás után; a sorvége jel fajtája nem számít."""
    assert name in after, f"nem készült el ez a fájl: {name}; ezek vannak: {sorted(after)}"
    return after[name].replace("\r\n", "\n")


GIVEN = "Szőny;5\nTűr;30\nÉrd;7\n".encode("cp1250")


def check_sum(solution, stdout):
    """a darabszámok összege"""
    out, _ = with_files({"regi_export.txt": GIVEN})
    assert out.strip() == "Összesen: 42", f"'Összesen: 42' kellene, ez jött: {out.strip()!r}"


def check_cities(solution, stdout):
    """varosok.txt: UTF-8, soronként egy név"""
    _, after = with_files({"regi_export.txt": GIVEN})
    got = _text(after, "varosok.txt").splitlines()
    assert got == ["Szőny", "Tűr", "Érd"], f"a városok ezek lettek: {got}"


def check_original(solution, stdout):
    """az eredeti fájl nem változik"""
    _, after = with_files({"regi_export.txt": GIVEN})
    assert "regi_export.txt" not in after, "a regi_export.txt átíródott; abból csak olvass"
