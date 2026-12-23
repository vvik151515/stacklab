"""F2 pb-datum: hónap és nap egy számban."""


def check_pack(solution, stdout):
    """csomagol: a nap az alsó öt biten"""
    for month, day, want in ((3, 15, 111), (1, 1, 33), (12, 31, 415), (8, 16, 272)):
        got = solution.csomagol(month, day)
        assert got == want, f"csomagol({month}, {day}) értéke {want} ({want:09b}) kellene, de {got!r} lett"


def check_unpack(solution, stdout):
    """kibont: visszaadja a párt"""
    for month, day, packed in ((3, 15, 111), (1, 1, 33), (12, 31, 415), (8, 16, 272)):
        got = tuple(solution.kibont(packed))
        assert got == (month, day), f"kibont({packed}) értéke {(month, day)} kellene, de {got} lett"
