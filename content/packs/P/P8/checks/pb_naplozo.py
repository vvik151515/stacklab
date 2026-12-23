"""P8 pb-naplozo: hozzáfűzés, hiányzó fájllal és üres válasszal."""

# ruff: noqa: F821 - the check runner provides with_files


def _text(after, name):
    """A fájl tartalma a futás után; a sorvége jel fajtája nem számít."""
    assert name in after, f"nem készült el ez a fájl: {name}; ezek vannak: {sorted(after)}"
    return after[name].replace("\r\n", "\n")


def check_added(solution, stdout):
    """a korábbi sorok megmaradnak, az új a végére kerül"""
    _, after = with_files({"naplo.txt": "régi 1\nrégi 2\n"}, "Elállt az eső\n")
    got = _text(after, "naplo.txt")
    assert got == "régi 1\nrégi 2\nElállt az eső\n", f"a fájl tartalma ez lett: {got!r}"


def check_new(solution, stdout):
    """ha még nincs naplo.txt"""
    _, after = with_files({}, "első\n")
    assert _text(after, "naplo.txt") == "első\n", f"új fájlnál ez lett a tartalom: {after}"


def check_empty(solution, stdout):
    """üres válasznál nincs változás"""
    _, after = with_files({"naplo.txt": "régi\n"}, "\n")
    assert after == {"naplo.txt": "régi\n"}, f"üres válasz után a fájl megváltozott: {after}"
    assert with_files({}, "\n")[1] == {}, "üres válasznál ne jöjjön létre fájl sem"


STDIN = "kedd: rendben\n"
