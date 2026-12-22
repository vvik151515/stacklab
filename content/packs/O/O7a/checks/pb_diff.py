"""O7a pb-diff: hozzáadott és törölt sorok száma."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


HEAD = "--- a/x.py\n+++ b/x.py\n@@ -1,2 +1,2 @@\n"


def check_example(solution, stdout):
    """a minta: kettő be, egy ki"""
    _eq(solution.szamol(HEAD + ' print("Étlap")\n-print("leves", 890)\n+print("leves", 950)\n+print("saláta", 1200)'), (2, 1), "a minta")


def check_only(solution, stdout):
    """csak törlés, csak hozzáadás, semmi"""
    _eq(solution.szamol(HEAD + "-a\n-b\n c"), (0, 2), "két törölt sor: az érték")
    _eq(solution.szamol(HEAD + "+a\n b"), (1, 0), "egy új sor: az érték")
    _eq(solution.szamol(HEAD + " a\n b"), (0, 0), "változatlan sorok: az érték")


def check_inside(solution, stdout):
    """a jel csak a sor elején számít"""
    _eq(solution.szamol(HEAD + " x = a - b\n+y = a - b + c\n+\n-"), (2, 1), "üres sor hozzáadása és törlése is számít: az érték")
