"""F2 pb-jelzes: egyetlen bit lekérdezése."""


def _is(solution, state, want):
    got = solution.riasszon(state)
    assert bool(got) == want, f"riasszon({state}): a várt válasz {want}, de {got!r} lett; bitekben {state:04b}"


def check_alone(solution, stdout):
    """csak a gyenge akku jelez"""
    _is(solution, 8, True)
    _is(solution, 0, False)


def check_together(solution, stdout):
    """más jelzés is be van kapcsolva"""
    for state in (9, 10, 12, 15):
        _is(solution, state, True)


def check_silent(solution, stdout):
    """más jelzések, de nem ez"""
    for state in (1, 2, 5, 7, 16):
        _is(solution, state, False)
