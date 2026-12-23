"""F3 gy-ekezetes: az ékezet csak akkor számít, ha a mintában is volt."""

BOOKS = ["A kor szelleme", "A kór", "Kórház a hegyen", "KÓR  és kór", "Az o\u0301ra", "Az ora"]


def _is(solution, query, want):
    before = list(BOOKS)
    got = solution.keres(BOOKS, query)
    assert BOOKS == before, "a címek listája nem változhat"
    assert got == want, f"keres(cimek, {query!r}) eredménye {want} kellene, de {got} lett"


def check_plain(solution, stdout):
    """ékezet nélküli minta: minden változat"""
    _is(solution, "kor", BOOKS[:4])
    _is(solution, "ORA", ["Az o\u0301ra", "Az ora"])


def check_accented(solution, stdout):
    """ékezetes minta: csak a pontos"""
    _is(solution, "kór", ["A kór", "Kórház a hegyen", "KÓR  és kór"])
    _is(solution, "KÓR", ["A kór", "Kórház a hegyen", "KÓR  és kór"])


def check_decomposed(solution, stdout):
    """bontott ékezet a mintában és a címben"""
    _is(solution, "ko\u0301r", ["A kór", "Kórház a hegyen", "KÓR  és kór"])
    _is(solution, "óra", ["Az o\u0301ra"])


def check_spaces(solution, stdout):
    """a szóközök továbbra sem számítanak"""
    _is(solution, " kór   és ", ["KÓR  és kór"])
    _is(solution, "kor\u00a0es", ["KÓR  és kór"])


def check_empty(solution, stdout):
    """üres minta és nincs találat"""
    _is(solution, "  ", [])
    _is(solution, "kör", [])
