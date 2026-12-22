"""F1 gy-gep: a mini processzor ugrása és a program memóriája."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def _sum(n):
    head = [("TOLT", 14), ("TAROL", 13), ("TOLT", 12), ("HOZZAAD", 13), ("TAROL", 12), ("TOLT", 13), ("HOZZAAD", 15)]
    return [*head, ("TAROL", 13), ("UGRIK", 2), ("TOLT", 12), ("KIIR", 0), ("ALLJ", 0), 0, 0, n, -1]


def check_loop(solution, stdout):
    """a ciklus helyes összeget ad"""
    _eq(solution.futtat(_sum(3)), [6], "a 3 + 2 + 1 program eredménye")
    _eq(solution.futtat(_sum(10)), [55], "a 10 + 9 + … + 1 program eredménye")


def check_twice(solution, stdout):
    """ugyanaz a program másodszorra is ugyanazt adja"""
    program = _sum(4)
    solution.futtat(program)
    _eq(solution.futtat(program), [10], "a második futtatás eredménye")


def check_untouched(solution, stdout):
    """a hívó listája nem változik"""
    program = _sum(4)
    solution.futtat(program)
    assert program == _sum(4), "a futtat megváltoztatta a kapott memóriát: dolgozz másolaton"


def check_jump_forward(solution, stdout):
    """az ugrás előre is a megadott rekeszre visz"""
    program = [("TOLT", 6), ("UGRIK", 3), ("ALLJ", 0), ("KIIR", 0), ("KIIR", 0), ("ALLJ", 0), 7]
    _eq(solution.futtat(program), [7, 7], "az előre ugró program eredménye")


def check_no_jump(solution, stdout):
    """nullánál nincs ugrás"""
    program = [("TOLT", 5), ("UGRIK", 3), ("ALLJ", 0), ("KIIR", 0), ("ALLJ", 0), 0]
    _eq(solution.futtat(program), [], "a nullánál nem ugró program eredménye")


def check_output(solution, stdout):
    """a beépített program kétszer [6]"""
    lines = [line.strip() for line in stdout.splitlines() if line.strip()]
    assert lines == ["[6]", "[6]"], f"két sor kellene, mindkettő [6], de ez jelent meg: {lines}"
