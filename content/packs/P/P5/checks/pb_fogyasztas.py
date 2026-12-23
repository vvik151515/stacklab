"""P5 pb-fogyasztas: liter 100 kilométeren."""


def check_sample(solution, stdout):
    """36 liter 600 kilométeren: 6.0"""
    got = solution.fogyasztas(36, 600)
    assert got is not None, "a függvény None-t adott vissza: hiányzik a return?"
    assert abs(got - 6) < 1e-9, f"fogyasztas(36, 600) = 6.0 kellene, de {got!r} lett"


def check_other(solution, stdout):
    """más számokkal is: 45 liter 500 km, 7 liter 140 km"""
    for liter, km, want in ((45, 500, 9.0), (7, 140, 5.0)):
        got = solution.fogyasztas(liter, km)
        assert got is not None and abs(got - want) < 1e-9, (
            f"fogyasztas({liter}, {km}) = {want} kellene, de {got!r} lett"
        )


def check_output(solution, stdout):
    """a program kiírja a 6.0-t"""
    assert stdout.strip() == "6.0", f"a kimenet 6.0 kellene legyen, ez jött: {stdout.strip()!r}"
