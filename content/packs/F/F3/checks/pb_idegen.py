"""F3 pb-idegen: a nem ASCII-karakterek kódpontjai."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_examples(solution, stdout):
    """a feladat példái"""
    _eq(solution.idegenek("Győr, Pécs"), ["U+0151", "U+00E9"], "idegenek('Győr, Pécs')")
    _eq(solution.idegenek("Eger"), [], "idegenek('Eger')")
    _eq(solution.idegenek(""), [], "idegenek('')")


def check_border(solution, stdout):
    """a határ két oldala"""
    _eq(solution.idegenek("\x7f"), [], "idegenek('\\x7f')")
    _eq(solution.idegenek("\x80"), ["U+0080"], "idegenek('\\x80')")


def check_form(solution, stdout):
    """négy vagy több jegy, minden előfordulás"""
    _eq(solution.idegenek("€ 😀 €"), ["U+20AC", "U+1F600", "U+20AC"], "idegenek('€ 😀 €')")
