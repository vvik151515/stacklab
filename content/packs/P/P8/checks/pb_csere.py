"""P8 pb-csere: az első találat, vagy a hiánya."""

# ruff: noqa: F821 - the check runner provides with_files


def _lines(text):
    return [line.strip() for line in with_files({"uzenetek.txt": text})[0].splitlines() if line.strip()]


def _want(text, want, what):
    got = _lines(text)
    assert got == want, f"{what}: {want} kellene, ez jött: {got}"


def check_first(solution, stdout):
    """csak az első cserekérés"""
    _want("jó\ncsere: kék helyett zöld\nez is csere\n", ["2. üzenet: csere: kék helyett zöld"], "két cserekérésnél")
    _want("csere\njó\n", ["1. üzenet: csere"], "ha rögtön az első sor az")


def check_last_line(solution, stdout):
    """a fájl utolsó sorában"""
    _want("jó\njó\nkérem a cserét, vagyis csere kell", ["3. üzenet: kérem a cserét, vagyis csere kell"], "az utolsó sornál")


def check_none(solution, stdout):
    """amikor nincs ilyen"""
    _want("jó\nszámla?\n", ["Nincs cserekérés."], "cserekérés nélkül")
    _want("", ["Nincs cserekérés."], "üres fájlnál")
