"""F1 gy-ablak: a kihasznált sebesség és az éjszakák száma, a régi hívások változatlanul."""


def _close(got, want, call):
    assert isinstance(got, (int, float)) and abs(got - want) < 1e-6 * max(1, want), (
        f"{call} értéke {want} kellene, de {got!r} lett"
    )


def check_old(solution, stdout):
    """a régi hívások ugyanazt adják"""
    _close(solution.masodperc(12500000, 100), 1, "masodperc(12500000, 100)")
    _close(solution.masodperc(1000, 100), 0.00008, "masodperc(1000, 100)")
    for amount, unit, want in ((1.5, "MiB", 1572864), (3, "KiB", 3072), (2, "GB", 2 * 1000**3), (5, "XB", None)):
        got = solution.bajtban(amount, unit)
        assert got == want, f"bajtban({amount}, {unit!r}) eddig {want} volt, most {got!r}; ez a függvény ne változzon"
    assert solution.felirat(3903) == "1 ó 5 p 3 mp", f"felirat(3903) eredménye megváltozott: {solution.felirat(3903)!r}"


def check_share(solution, stdout):
    """lassabb vonalon több idő kell"""
    _close(solution.masodperc(12500000, 100, 50), 2, "masodperc(12500000, 100, 50)")
    _close(solution.masodperc(12500000, 100, 80), 1.25, "masodperc(12500000, 100, 80)")
    _close(solution.masodperc(12500000, 100, 100), 1, "masodperc(12500000, 100, 100)")


def check_nights(solution, stdout):
    """a megkezdett éjszaka is számít"""
    for seconds, hours, want in (
        (60000, 8, 3),
        (28800, 8, 1),
        (28801, 8, 2),
        (28799, 8, 1),
        (57600, 8, 2),
        (3601, 1, 2),
        (10, 6, 1),
    ):
        got = solution.ejszakak(seconds, hours)
        assert got == want, f"ejszakak({seconds}, {hours}) értéke {want} kellene, de {got!r} lett"


def check_nothing(solution, stdout):
    """nulla másodperchez nem kell éjszaka"""
    got = solution.ejszakak(0, 8)
    assert got == 0, f"ejszakak(0, 8) értéke 0 kellene, de {got!r} lett"
