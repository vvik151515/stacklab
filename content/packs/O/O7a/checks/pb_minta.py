"""O7a pb-minta: egyszerűsített .gitignore-szabályok."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


MINTAK = ["*.log", "naplok/", "jelszo.txt"]


def check_example(solution, stdout):
    """a minta"""
    for ut, want in [("ma.log", True), ("naplok/ma.txt", True), ("titkok/jelszo.txt", True), ("pakolas.py", False)]:
        _eq(solution.kihagyja(ut, MINTAK), want, f"kihagyja({ut!r})")


def check_close(solution, stdout):
    """hasonló nevek, amelyeket nem szabad kihagyni"""
    for ut in ["naplok_regi/a.txt", "naplok.txt", "log.py", "ma.log.txt", "regi_jelszo.txt", "jelszo.txt.py", "a/naplok/b.txt"]:
        _eq(solution.kihagyja(ut, MINTAK), False, f"kihagyja({ut!r})")


def check_deep(solution, stdout):
    """a végződés mélyebb mappában is számít; minta nélkül semmi nem marad ki"""
    _eq(solution.kihagyja("a/b/c.log", MINTAK), True, "kihagyja('a/b/c.log')")
    _eq(solution.kihagyja("naplok/a/b.txt", MINTAK), True, "kihagyja('naplok/a/b.txt')")
    _eq(solution.kihagyja("ma.log", []), False, "minta nélkül: az érték")
