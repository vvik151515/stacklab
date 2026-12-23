"""P5 pb-egyezik: két mérés összevetése tűréssel."""


def _expect(solution, want, *args, **kwargs):
    shown = ", ".join([repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()])
    got = solution.egyezik(*args, **kwargs)
    assert got is want, f"egyezik({shown}) értéke {want} kellene, de {got!r} lett"


def check_close(solution, stdout):
    """közeli mérések, mindkét irányban"""
    _expect(solution, True, 21.4, 21.6)
    _expect(solution, True, 21.6, 21.4)
    _expect(solution, True, 20.0, 20.0)


def check_far(solution, stdout):
    """távoli mérések, mindkét irányban"""
    _expect(solution, False, 19.0, 24.0)
    _expect(solution, False, 24.0, 19.0)


def check_tolerance(solution, stdout):
    """a hívó más tűrést is megadhat"""
    _expect(solution, False, 21.4, 21.6, tures=0.1)
    _expect(solution, True, 19, 24, 6)


def check_border(solution, stdout):
    """ha az eltérés pontosan a tűrés, az már nem kisebb nála"""
    _expect(solution, False, 5, 6, tures=1)
    _expect(solution, False, 5.0, 5.5)
