"""F3 pb-regi: cp1250 adat, amelyet cp1252-vel olvastak."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a feladat példája"""
    _eq(solution.javit("Gyõri fûtõmû"), "Győri fűtőmű", "javit('Gyõri fûtõmû')")


def check_capital(solution, stdout):
    """nagybetűk és jó betűk"""
    _eq(solution.javit("Õrség, ÛRÁLLOMÁS"), "Őrség, ŰRÁLLOMÁS", "javit('Õrség, ÛRÁLLOMÁS')")
    _eq(solution.javit("Pécs"), "Pécs", "javit('Pécs')")
