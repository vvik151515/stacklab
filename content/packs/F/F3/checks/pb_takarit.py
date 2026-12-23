"""F3 pb-takarit: láthatatlan karakterek kivétele."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_space(solution, stdout):
    """nem törhető szóköz"""
    _eq(solution.takarit("Kiss\u00a0Anna"), "Kiss Anna", "takarit('Kiss\\u00a0Anna')")


def check_gone(solution, stdout):
    """a három másik"""
    _eq(solution.takarit("srv\u00adweb01"), "srvweb01", "takarit('srv\\u00adweb01')")
    _eq(solution.takarit("db01\u200b"), "db01", "takarit('db01\\u200b')")
    _eq(solution.takarit("\ufeffnév"), "név", "takarit('\\ufeffnév')")


def check_rest(solution, stdout):
    """minden más marad"""
    _eq(solution.takarit(" két  szóköz "), " két  szóköz ", "takarit(' két  szóköz ')")
    _eq(solution.takarit("Győr"), "Győr", "takarit('Győr')")
