"""I5a pb-belepo: under, regardless of, unless."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def _all(solution, rows):
    for age, member, want in rows:
        _eq(solution.ar(age, member), want, f"ar({age}, {member})")


def check_children(solution, stdout):
    """under 6: ingyenes, tagságtól függetlenül"""
    _all(solution, ((5, False, 0), (5, True, 0), (0, True, 0), (6, False, 2400), (6, True, 1800)))


def check_members(solution, stdout):
    """tagok, 65 év alatt és fölött"""
    _all(solution, ((30, True, 1800), (64, True, 1800), (65, True, 900), (80, True, 900)))


def check_others(solution, stdout):
    """aki nem tag, teljes árat fizet"""
    _all(solution, ((64, False, 2400), (65, False, 2400), (80, False, 2400)))
    _eq(solution.ar(30), 2400, "ar(30)")
