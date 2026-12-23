"""F3 pb-betu: számolás betűkkel."""

# ruff: noqa: F821 - the check runner provides predicted


def check_d(solution, stdout):
    """ord('D')"""
    predicted("a", 68, "az A után három hellyel áll")


def check_e(solution, stdout):
    """negyedik betű az a után"""
    predicted("b", "e", "b, c, d, és utána?")


def check_nine(solution, stdout):
    """ord('9')"""
    predicted("c", 57, "a számjegyek is sorban állnak, 48-tól")
