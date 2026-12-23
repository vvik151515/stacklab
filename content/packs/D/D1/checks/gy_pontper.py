"""D1 gy-pontper: a keresési útvonal és az aktuális mappa."""

UTVONAL = [
    ("rendszer", {"where.exe", "tar.exe"}),
    ("eszkozok", {"code.cmd", "tar.cmd"}),
]
ITT = {"mentes.cmd", "tar.exe", "leltar.py"}


def _eq(solution, name, parancs, want, itt=ITT):
    got = getattr(solution, name)(UTVONAL, parancs, itt)
    assert got == want, (
        f"{name}(utvonal, {parancs!r}, itt) értéke {want!r} kellene, de {got!r} lett; itt: {sorted(itt)}"
    )


def check_plain_name(solution, stdout):
    """puszta név: csak a keresési útvonal számít"""
    _eq(solution, "indul", "tar", "rendszer/tar.exe")
    _eq(solution, "indul", "Code", "eszkozok/code.cmd")
    _eq(solution, "indul", "mentes", None)


def check_here(solution, stdout):
    """./ kezdet: csak az aktuális mappa"""
    _eq(solution, "indul", "./mentes", "itt/mentes.cmd")
    _eq(solution, "indul", "./TAR", "itt/tar.exe")
    _eq(solution, "indul", "./leltar.py", "itt/leltar.py")
    _eq(solution, "indul", "./where", None)


def check_advice(solution, stdout):
    """tanács, ha a fájl itt van"""
    _eq(solution, "tanacs", "mentes", "./mentes")
    _eq(solution, "tanacs", "leltar.py", "./leltar.py")


def check_no_advice(solution, stdout):
    """tanács csak akkor, ha tényleg segít"""
    _eq(solution, "tanacs", "tar", None)
    _eq(solution, "tanacs", "nincs", None)
    _eq(solution, "tanacs", "./nincs", None)
    _eq(solution, "tanacs", "mentes", None, set())
    _eq(solution, "tanacs", "./mentes", None)
