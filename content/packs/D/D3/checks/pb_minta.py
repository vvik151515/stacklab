"""D3 pb-minta: a mintát más időpontokon is kipróbáljuk."""

from datetime import datetime

OTHERS = (datetime(2026, 3, 28, 23, 40), datetime(2027, 11, 5, 7, 9), datetime(2024, 2, 29, 0, 59))


def _case(solution, name, right, keep):
    """A tanuló mintájával olvassuk azt, amit a helyes minta ír ki."""
    minta = getattr(solution, name)
    assert minta != "?", f"{name}: ez még üres"
    for t in OTHERS:
        szoveg = t.strftime(right)
        want = t if keep == "time" else datetime(t.year, t.month, t.day)
        try:
            got = datetime.strptime(szoveg, minta)
        except ValueError as exc:
            raise AssertionError(f"{name}: a {szoveg!r} szöveget ezzel a mintával nem lehet beolvasni: {exc}") from None
        assert got == want, f"{name}: a {szoveg!r} szövegből {want} kellene, de ezzel a mintával {got} lesz belőle"


def check_server(solution, stdout):
    """2026-03-28 23:40"""
    _case(solution, "szerver_minta", "%Y-%m-%d %H:%M", "time")


def check_invoice(solution, stdout):
    """28.03.2026"""
    _case(solution, "nemet_szamla_minta", "%d.%m.%Y", "day")


def check_log(solution, stdout):
    """[2026/03/28 23.40]"""
    _case(solution, "naplo_minta", "[%Y/%m/%d %H.%M]", "time")


def check_backup(solution, stdout):
    """mentes-20260328-2340.zip"""
    _case(solution, "mentes_minta", "mentes-%Y%m%d-%H%M.zip", "time")


def check_english(solution, stdout):
    """03/28/26"""
    _case(solution, "angol_minta", "%m/%d/%y", "day")
