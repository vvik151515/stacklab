"""P6 pb-monogram: vágás, átalakítás, összefűzés."""


def check_names(solution, stdout):
    """egy, két és három név"""
    for nev, want in (("kovács anna mária", "K. A. M."), ("Nagy Béla", "N. B."), ("zita", "Z.")):
        got = solution.monogram(nev)
        assert got == want, f"monogram({nev!r}) értéke {want!r} kellene, de {got!r} lett"


def check_spaces(solution, stdout):
    """több szóköz a nevek között"""
    try:
        got = solution.monogram("kis   éva")
    except IndexError:
        got = "IndexError"
    assert got == "K. É.", (
        f"monogram('kis   éva') értéke 'K. É.' kellene, de {got!r} lett: melyik split nyeli el a szóközöket?"
    )
