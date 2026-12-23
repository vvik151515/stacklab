"""F7 pb-nyelvtan: 2DIGIT ":" 2DIGIT [ "!" ]."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_good(solution, stdout):
    """ami megfelel a nyelvtannak"""
    for text in ("06:30", "06:30!", "99:99", "00:00!"):
        _eq(solution.jo_alak(text), True, f"jo_alak({text!r})")


def check_parts(solution, stdout):
    """pontosan két-két számjegy, köztük kettőspont"""
    for text in ("6:30", "06:3", "006:30", "0630", "06:30:00", "ab:cd", "0a:30", "a6:30", "06:3a", "", ":"):
        _eq(solution.jo_alak(text), False, f"jo_alak({text!r})")


def check_mark(solution, stdout):
    """legfeljebb egy felkiáltójel, a végén"""
    for text in ("06:30!!", "!06:30", "06!:30"):
        _eq(solution.jo_alak(text), False, f"jo_alak({text!r})")
