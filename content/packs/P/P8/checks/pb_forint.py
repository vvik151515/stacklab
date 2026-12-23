"""P8 pb-forint: írás másik fájlba, soronként."""

# ruff: noqa: F821 - the check runner provides with_files


def _text(after, name):
    """A fájl tartalma a futás után; a sorvége jel fajtája nem számít."""
    assert name in after, f"nem készült el ez a fájl: {name}; ezek vannak: {sorted(after)}"
    return after[name].replace("\r\n", "\n")


GIVEN = "vaj;1250\nsó;200\nrizs;700\n"


def check_original(solution, stdout):
    """az arlista.txt érintetlen"""
    _, after = with_files({"arlista.txt": GIVEN})
    assert after.get("arlista.txt") == GIVEN, f"az eredeti árlista ez lett: {after.get('arlista.txt')!r}"


def check_new(solution, stdout):
    """arlista_uj.txt: soronként egy tétel, emelt árral"""
    _, after = with_files({"arlista.txt": GIVEN, "arlista_uj.txt": "tegnapi;1\n"})
    got = _text(after, "arlista_uj.txt")
    assert got.splitlines() == ["vaj;1375", "só;220", "rizs;770"], f"az új árlista ez lett: {got!r}"
