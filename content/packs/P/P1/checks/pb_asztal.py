"""P1 pb-asztal: felfelé lépő egészosztás és az üres helyek."""

# ruff: noqa: F821 - the check runner provides numbers and run_with


def _two(people, seats, tables, free):
    _, out = run_with({"resztvevok": people, "ferohely": seats})
    got = [float(n) for n in numbers(out)[-2:]]
    told = f"{people} résztvevőnél, {seats} fős asztalokkal"
    assert len(got) == 2, f"{told} két számot vártam: az asztalokét és az üres székekét; ez jött: {out.strip()!r}"
    assert got[0] == tables, f"{told} {tables} asztal kell, a program szerint {got[0]:g}"
    assert got[1] == free, f"{told} {free} szék marad üresen, a program szerint {got[1]:g}"


def check_output(solution, stdout):
    """a két sor a kért formában"""
    lines = [" ".join(line.split()) for line in stdout.strip().splitlines()]
    assert lines[-2:] == ["Asztalok: 7", "Üres székek: 2"], f"ezt a két sort vártam: Asztalok: 7, Üres székek: 2; ez jött: {lines}"


def check_exact(solution, stdout):
    """pontosan kijön: 24 résztvevő"""
    _two(24, 4, 6, 0)


def check_one_more(solution, stdout):
    """eggyel több: 25 résztvevő"""
    _two(25, 4, 7, 3)


def check_other_tables(solution, stdout):
    """más méretű asztalok: 41 résztvevő, 10 fős asztalok"""
    _two(41, 10, 5, 9)
