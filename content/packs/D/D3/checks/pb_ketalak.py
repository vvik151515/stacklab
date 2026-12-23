"""D3 pb-ketalak: két írásmód, minden másra ValueError."""

from datetime import datetime


def check_first(solution, stdout):
    """2026-03-28 23:40 alak"""
    for szoveg, want in (("2026-03-28 23:40", datetime(2026, 3, 28, 23, 40)), ("2027-11-05 00:09", datetime(2027, 11, 5, 0, 9))):
        got = solution.idopont(szoveg)
        assert got == want, f"idopont({szoveg!r}): {want} kellene, de {got!r} lett"


def check_second(solution, stdout):
    """28.03.2026 23:40 alak"""
    for szoveg, want in (("28.03.2026 23:40", datetime(2026, 3, 28, 23, 40)), ("05.11.2027 00:09", datetime(2027, 11, 5, 0, 9))):
        try:
            got = solution.idopont(szoveg)
        except ValueError as exc:
            raise AssertionError(f"idopont({szoveg!r}): ez a másik űrlap alakja, mégis kivétel jött: {exc}") from None
        assert got == want, f"idopont({szoveg!r}): {want} kellene, de {got!r} lett"


def check_neither(solution, stdout):
    """egyik alakra sem illik"""
    for szoveg in ("tegnap este", "", "2026-02-30 10:00", "2026/03/28 23:40", "28.13.2026 23:40"):
        try:
            got = solution.idopont(szoveg)
        except ValueError as exc:
            assert szoveg in str(exc), f"idopont({szoveg!r}): az üzenetben legyen benne a kapott szöveg; ez jött: {exc}"
            continue
        raise AssertionError(f"idopont({szoveg!r}): ValueError kellene, de a függvény ezt adta: {got!r}")
