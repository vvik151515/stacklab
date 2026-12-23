"""E2a pb-atiras: az uszoda új sávja, bármelyik változatból."""


def _hours(solution, hours, want):
    for ora in hours:
        got = solution.ar(ora)
        assert got == want, f"{ora} órakor {want} forint kellene, de {got!r} lett"


def check_new(solution, stdout):
    """az új sáv: 16-tól, 18 előtt"""
    _hours(solution, (16, 17), 2000)


def check_old(solution, stdout):
    """ami nem változott, a határok két oldalán is"""
    _hours(solution, range(6, 12), 1800)
    _hours(solution, range(12, 16), 2400)
    _hours(solution, range(18, 23), 1500)
