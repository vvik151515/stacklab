"""P5 pb-satrak: felfelé kerekítés, elhagyható férőhellyel."""


def check_default(solution, stdout):
    """négyszemélyes sátrak: 9 fő, 8 fő, 1 fő, 0 fő"""
    for fo, want in ((9, 3), (8, 2), (1, 1), (0, 0)):
        got = solution.satrak(fo)
        assert got == want, f"satrak({fo}) értéke {want} kellene, de {got!r} lett"


def check_size(solution, stdout):
    """más méretű sátorral"""
    for args, want in (((9, 6), 2), ((12, 6), 2), ((7, 2), 4)):
        got = solution.satrak(*args)
        assert got == want, f"satrak{args} értéke {want} kellene, de {got!r} lett"
    got = solution.satrak(13, ferohely=6)
    assert got == 3, f"satrak(13, ferohely=6) értéke 3 kellene, de {got!r} lett"
