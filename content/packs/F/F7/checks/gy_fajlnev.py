"""F7 gy-fajlnev: rpartition a leírásából."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_last_dot(solution, stdout):
    """az utolsó pontnál vág"""
    for name, want in (("kutya.png", ("kutya", "png")), ("a.b.c", ("a.b", "c")), ("tabor.2026.jpg", ("tabor.2026", "jpg"))):
        _eq(solution.szetvag(name), want, f"szetvag({name!r})")


def check_none(solution, stdout):
    """nincs kiterjesztés"""
    for name in ("README", ".gitignore"):
        _eq(solution.szetvag(name), (name, ""), f"szetvag({name!r})")


def check_dot_first(solution, stdout):
    """a név elején és közben is van pont"""
    _eq(solution.szetvag(".profil.txt"), (".profil", "txt"), "szetvag('.profil.txt')")
