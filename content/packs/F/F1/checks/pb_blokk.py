"""F1 pb-blokk: megkezdett blokk, a határon is."""


def _blocks(solution, cases):
    for size, want in cases:
        got = solution.blokkok(size)
        assert got == want, f"{size} bájthoz {want} blokk kell, de {got!r} lett"


def check_exact(solution, stdout):
    """pontosan egész blokk"""
    _blocks(solution, ((4096, 1), (8192, 2), (4096 * 100, 100)))


def check_empty(solution, stdout):
    """üres fájl"""
    _blocks(solution, ((0, 0),))


def check_started(solution, stdout):
    """megkezdett blokk"""
    _blocks(solution, ((1, 1), (4095, 1), (4097, 2), (8191, 2), (8193, 3)))
