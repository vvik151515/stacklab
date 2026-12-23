"""O7a gy-friss: a gy-forro programja korláttal és kihagyott leírásokkal."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


NAPLO = """commit Halkabb zene

hang.py
kepek.py
commit Revert "Új pálya"

palya.py
hang.py
commit Leírás a hangokhoz

README.md
hang.py
commit Új pálya

palya.py
hang.py
commit Kezdés

palya.py
kepek.py
hang.py
README.md"""


def check_old(solution, stdout):
    """korlát nélkül, mint eddig"""
    _eq(solution.forro(NAPLO, 1), [("hang.py", 4), ("kepek.py", 2), ("palya.py", 2)], "forro(NAPLO, 1)")
    _eq(solution.forro(NAPLO, 3), [("hang.py", 4)], "forro(NAPLO, 3)")
    _eq(solution.forro("", 1), [], "forro('', 1)")


def check_last(solution, stdout):
    """csak az utolsó néhány számító commit"""
    _eq(solution.forro(NAPLO, 1, 1), [("hang.py", 1), ("kepek.py", 1)], "forro(NAPLO, 1, 1)")
    _eq(solution.forro(NAPLO, 1, 2), [("hang.py", 2), ("kepek.py", 1)], "forro(NAPLO, 1, 2)")
    _eq(solution.forro(NAPLO, 1, 3), [("hang.py", 3), ("kepek.py", 1), ("palya.py", 1)], "forro(NAPLO, 1, 3)")
    _eq(solution.forro(NAPLO, 1, 99), solution.forro(NAPLO, 1), "forro(NAPLO, 1, 99)")


def check_zero(solution, stdout):
    """a nulla nem azt jelenti, hogy nincs korlát"""
    _eq(solution.forro(NAPLO, 1, 0), [], "forro(NAPLO, 1, 0)")


def check_notes(solution, stdout):
    """a .md végű fájlok kimaradnak, de csak azok"""
    text = "commit Egy\n\nREADME.md\nmd.py\ndocs/hang.md\ncommit Kettő\n\na.md.txt"
    _eq(solution.forro(text, 1), [("a.md.txt", 1), ("md.py", 1)], "az érték")
