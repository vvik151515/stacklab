"""I5a pb-hany: expected és got."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_more(solution, stdout):
    """több argumentum a kelleténél"""
    for text, want in (("divmod expected 2 arguments, got 3", 1), ("sorted expected 1 argument, got 4", 3)):
        _eq(solution.elteres(text), want, f"elteres({text!r})")


def check_fewer(solution, stdout):
    """kevesebb argumentum"""
    for text, want in (("divmod expected 2 arguments, got 1", -1), ("pow expected 12 arguments, got 10", -2)):
        _eq(solution.elteres(text), want, f"elteres({text!r})")


def check_long_name(solution, stdout):
    """a függvény neve több szóból is állhat"""
    text = "the function divmod expected 2 arguments, got 0"
    _eq(solution.elteres(text), -2, f"elteres({text!r})")
