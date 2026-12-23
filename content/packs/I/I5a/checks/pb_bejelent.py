"""I5a pb-bejelent: egy hibajelentés részei."""

# ruff: noqa: F821 - the check runner provides predicted


def check_steps(solution, stdout):
    """a lépések"""
    predicted("b", "Steps to reproduce", "felszólító mondat: ezt kell tenni")
    predicted("e", "Steps to reproduce", "felszólító mondat: ezt kell tenni")


def check_results(solution, stdout):
    """várt és tényleges"""
    predicted("a", "Actual", "ez történt, és ez a furcsa eredmény")
    predicted("d", "Expected", "ezt adná a kézi számolás")


def check_rest(solution, stdout):
    """ami nem segít"""
    predicted("c", "nem kell bele", "érzés, amelyből nem lehet megismételni a hibát")
