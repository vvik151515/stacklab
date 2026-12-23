"""P8 pb-kulon: feldolgozó függvény, amely sorokat kap."""


def check_longest(solution, stdout):
    """a leghosszabb sor, sorvége jel nélkül"""
    got = solution.leghosszabb(["a\n", "bbb\n", "cc\n"])
    assert got == "bbb", f"'bbb' kellene, ez jött: {got!r}"


def check_tie(solution, stdout):
    """egyezésnél az első, akkor is, ha a másik után nincs vagy van sorvége jel"""
    for rows in (["kék\n", "zöl\n"], ["kék", "zöl\n"]):
        got = solution.leghosszabb(rows)
        assert got == "kék", f"a {rows} sorokra 'kék' kellene, ez jött: {got!r}"


def check_nothing(solution, stdout):
    """sorok nélkül üres szöveg"""
    assert solution.leghosszabb([]) == "", f"üres listára '' kellene, ez jött: {solution.leghosszabb([])!r}"


def check_main(solution, stdout):
    """a főprogram kiírja"""
    assert stdout.strip() == "a kertben harmat csillog,", f"a vers leghosszabb sora kellene, ez jött: {stdout.strip()!r}"
