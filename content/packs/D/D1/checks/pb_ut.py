"""D1 pb-ut: hová visz egy relatív útvonal?"""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_dot(solution, stdout):
    """a pont helyben marad"""
    for ut, want in (("./regi", "tanulas/tura/regi"), (".", "tanulas/tura"), ("regi/./uj", "tanulas/tura/regi/uj")):
        _eq(solution.hova("tanulas/tura", ut), want, f"hova('tanulas/tura', {ut!r})")


def check_parent(solution, stdout):
    """a két pont továbbra is kifelé lép"""
    for ut, want in (("../zene", "tanulas/zene"), ("..", "tanulas"), ("./../zene", "tanulas/zene"), ("regi", "tanulas/tura/regi")):
        _eq(solution.hova("tanulas/tura", ut), want, f"hova('tanulas/tura', {ut!r})")
