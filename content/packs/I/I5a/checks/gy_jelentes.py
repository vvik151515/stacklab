"""I5a gy-jelentes: összefoglaló angolul."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def _all(solution, rows):
    for args, want in rows:
        _eq(solution.jelentes(*args), want, f"jelentes{args}")


def check_copied(solution, stdout):
    """a másoltak mondata mindig megjelenik"""
    _all(solution, (((3, 0, []), "3 photos copied."), ((1, 0, []), "1 photo copied."), ((0, 0, []), "No photos copied.")))


def check_skipped(solution, stdout):
    """kihagyott csak akkor, ha volt"""
    _all(solution, (((2, 1, []), "2 photos copied. 1 photo skipped."), ((1, 5, []), "1 photo copied. 5 photos skipped.")))


def check_failed(solution, stdout):
    """egy, két és három hibás név"""
    _all(
        solution,
        (
            ((0, 0, ["a.jpg"]), "No photos copied. 1 photo failed: a.jpg."),
            ((4, 0, ["a.jpg", "b.jpg"]), "4 photos copied. 2 photos failed: a.jpg and b.jpg."),
            ((4, 1, ["a", "b", "c"]), "4 photos copied. 1 photo skipped. 3 photos failed: a, b and c."),
        ),
    )


def check_at_most_three(solution, stdout):
    """legfeljebb három név, utána a maradék száma"""
    _all(
        solution,
        (
            ((1, 0, ["a", "b", "c", "d"]), "1 photo copied. 4 photos failed: a, b, c and 1 more."),
            ((1, 0, ["a", "b", "c", "d", "e"]), "1 photo copied. 5 photos failed: a, b, c and 2 more."),
        ),
    )
