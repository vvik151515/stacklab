"""P8 gy-ketlista: két névsor, eltérő tárolással."""

# ruff: noqa: F821 - the check runner provides with_files


def _lines(first, second):
    out, _ = with_files({"jelentkezett.txt": first, "befizetett.txt": second})
    return [line.strip() for line in out.splitlines() if line.strip()]


def _bom(text):
    return text.encode("utf-8-sig")


def check_shown(solution, stdout):
    """a mellékelt két lista"""
    got = [line.strip() for line in stdout.splitlines() if line.strip()]
    want = ["Nem fizetett: Béla, Dóra", "Nem jelentkezett: Emil"]
    assert got == want, f"{want} kellene, ez jött: {got}"


def check_plain(solution, stdout):
    """BOM nélkül is, rendezve"""
    got = _lines("Zoli\nÁgi\nBea\nKis Éva\n", "Bea\nXénia\nCili\n")
    want = ["Nem fizetett: Kis Éva, Zoli, Ági", "Nem jelentkezett: Cili, Xénia"]
    assert got == want, f"{want} kellene, ez jött: {got}"


def check_other_side(solution, stdout):
    """most a jelentkezők fájlja kezdődik BOM-mal"""
    got = _lines(_bom("Bea\r\nCili\r\n"), "Bea \n\n")
    assert got == ["Nem fizetett: Cili", "Nem jelentkezett: senki"], f"a BOM a másik fájlban is lehet: {got}"


def check_nobody(solution, stdout):
    """ha mindenki rendben van"""
    got = _lines("A\nB\n", "B\nA")
    assert got == ["Nem fizetett: senki", "Nem jelentkezett: senki"], f"egyező listáknál ez jött: {got}"
