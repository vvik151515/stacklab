"""F1 pb-utasitas: két új utasítás a mini processzorban."""


def _runs(solution, program, want):
    got = solution.futtat(program)
    assert got == want, f"futtat({program}) eredménye {want} kellene, de {got!r} lett"


def check_old(solution, stdout):
    """a régi utasítások tovább működnek"""
    _runs(solution, [("TOLT", 9), ("HOZZAAD", 1), ("KIIR", None), ("KIIR", None)], [10, 10])


def check_subtract(solution, stdout):
    """KIVON"""
    _runs(solution, [("TOLT", 9), ("KIVON", 4), ("KIIR", None)], [5])
    _runs(solution, [("TOLT", 3), ("KIVON", 8), ("KIVON", -1), ("KIIR", None)], [-4])


def check_clear(solution, stdout):
    """TOROL"""
    _runs(solution, [("TOLT", 9), ("TOROL", None), ("KIIR", None)], [0])
    _runs(solution, [("TOLT", 9), ("KIIR", None), ("TOROL", None), ("HOZZAAD", 2), ("KIIR", None)], [9, 2])
