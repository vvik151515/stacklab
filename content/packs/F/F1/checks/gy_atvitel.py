"""F1 gy-atvitel: méret bájtban, átviteli idő, felirat."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_bytes(solution, stdout):
    """bajtban: ezres és 1024-es egységek"""
    for amount, unit, want in (
        (1, "B", 1),
        (3, "kB", 3000),
        (1, "MB", 1000**2),
        (4.7, "GB", 4700000000),
        (2, "TB", 2 * 1000**4),
        (3, "KiB", 3072),
        (1.5, "MiB", 1572864),
        (1, "GiB", 1024**3),
        (1, "TiB", 1024**4),
    ):
        _eq(solution.bajtban(amount, unit), want, f"bajtban({amount}, {unit!r})")


def check_whole(solution, stdout):
    """bajtban: egész szám, kerekítve"""
    got = solution.bajtban(1.1, "MB")
    assert isinstance(got, int) and got == 1100000, f"bajtban(1.1, 'MB') egész 1100000 legyen, de {got!r} lett"


def check_unknown(solution, stdout):
    """bajtban: ismeretlen egységre None"""
    _eq(solution.bajtban(5, "XB"), None, "bajtban(5, 'XB')")


def check_seconds(solution, stdout):
    """masodperc: bájt és bit"""
    got = solution.masodperc(12500000, 100)
    assert abs(got - 1) < 1e-9, f"12,5 MB 100 Mbit/s-on pontosan 1 másodperc, de {got!r} lett; egy bájt hány bit?"
    got = solution.masodperc(1000, 100)
    assert abs(got - 0.00008) < 1e-12, f"1000 bájt 100 Mbit/s-on 0.00008 másodperc, de {got!r} lett; itt még ne kerekíts"
    got = solution.masodperc(1000**3, 1000)
    assert abs(got - 8) < 1e-9, f"1 GB 1000 Mbit/s-on 8 másodperc, de {got!r} lett"


def check_label(solution, stdout):
    """felirat: óra, perc, másodperc"""
    for seconds, want in ((3903, "1 ó 5 p 3 mp"), (0, "0 ó 0 p 0 mp"), (59, "0 ó 0 p 59 mp"), (90000, "25 ó 0 p 0 mp")):
        _eq(solution.felirat(seconds), want, f"felirat({seconds})")


def check_round_up(solution, stdout):
    """felirat: előbb felfelé kerekít, azután bont"""
    _eq(solution.felirat(59.2), "0 ó 1 p 0 mp", "felirat(59.2)")
    _eq(solution.felirat(3599.5), "1 ó 0 p 0 mp", "felirat(3599.5)")
