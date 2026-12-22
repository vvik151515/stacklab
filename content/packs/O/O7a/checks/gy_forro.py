"""O7a gy-forro: a leggyakrabban változó fájlok."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


NAPLO = """commit Olcsóbb tea

etlap.py
commit Revert "Olcsóbb tea"

etlap.py
commit Limonádé az étlapra

etlap.py
README.md"""


def check_example(solution, stdout):
    """a minta, kétféle küszöbbel"""
    _eq(solution.forro(NAPLO, 1), [("etlap.py", 2), ("README.md", 1)], "forro(NAPLO, 1)")
    _eq(solution.forro(NAPLO, 2), [("etlap.py", 2)], "forro(NAPLO, 2)")
    _eq(solution.forro(NAPLO, 3), [], "forro(NAPLO, 3)")


def check_ties(solution, stdout):
    """azonos darabszámnál ábécérend"""
    _eq(solution.forro("commit Egy\n\nc.py\nb.py\ncommit Két\n\na.py\nc.py", 1), [("c.py", 2), ("a.py", 1), ("b.py", 1)], "az érték")


def check_revert(solution, stdout):
    """a visszavonás minden fájlja kimarad, de csak az"""
    text = 'commit Revert "X"\n\na.py\nb.py\ncommit Reverting is easy\n\na.py\ncommit Üres commit'
    _eq(solution.forro(text, 1), [("a.py", 1)], "az érték")


def check_empty(solution, stdout):
    """üres napló"""
    _eq(solution.forro("", 1), [], "forro('', 1)")
