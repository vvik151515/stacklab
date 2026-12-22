"""I5a pb-uzenet: egyes és többes szám."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_sentences(solution, stdout):
    """nulla, egy és több üzenet"""
    for n, want in ((0, "no new messages"), (1, "1 new message"), (2, "2 new messages"), (11, "11 new messages"), (99, "99 new messages")):
        _eq(solution.ertesites(n), f"You have {want}.", f"ertesites({n})")


def check_many(solution, stdout):
    """more than 99"""
    for n in (100, 101, 5000):
        _eq(solution.ertesites(n), "You have more than 99 new messages.", f"ertesites({n})")
