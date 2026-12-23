"""P8 pb-meghivo: üdvözlés soronként, sorvége jel nélkül."""

# ruff: noqa: F821 - the check runner provides with_files


def _lines(text):
    return with_files({"vendegek.txt": text})[0].splitlines()


def check_greeting(solution, stdout):
    """mindenkinek egy sor"""
    want = ["Kedves Dóra!", "Kedves Emil!", "Kedves Kis Éva!"]
    got = _lines("Dóra\nEmil\nKis Éva\n")
    assert got == want, f"a Dóra, Emil, Kis Éva listára {want} kellene, ez jött: {got}"


def check_last(solution, stdout):
    """az utolsó sor után nincs sorvége jel"""
    got = _lines("Dóra\nEmil")
    assert got == ["Kedves Dóra!", "Kedves Emil!"], f"ha a fájl utolsó sorát nem zárja sorvége jel: {got}"
