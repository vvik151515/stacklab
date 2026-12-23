"""P9 pb-none: egy sor mezői, rossz sornál ValueError."""


def check_good(solution, stdout):
    """jó sorok, a határok is"""
    for sor, want in [("hétfő;8;05", ("hétfő", 8, 5)), ("kedd;0;0\n", ("kedd", 0, 0)), ("péntek;23;59", ("péntek", 23, 59))]:
        got = solution.mezok(sor)
        assert got == want, f"mezok({sor!r}) értéke {want!r} kellene, de {got!r} lett"


def _raises(solution, sor):
    try:
        got = solution.mezok(sor)
    except ValueError:
        return
    except Exception as exc:
        raise AssertionError(f"mezok({sor!r}): ValueError kellene, de {type(exc).__name__} jött") from None
    raise AssertionError(f"mezok({sor!r}): ValueError kellene, de a függvény ezt adta: {got!r}")


def check_fields(solution, stdout):
    """nem három mező"""
    for sor in ("hétfő;8", "hétfő", "", "hétfő;8;5;1"):
        _raises(solution, sor)


def check_numbers(solution, stdout):
    """nem egész szám"""
    for sor in ("hétfő;nyolc;5", "hétfő;8;", "hétfő;8;1.5"):
        _raises(solution, sor)


def check_range(solution, stdout):
    """nem létező időpont"""
    for sor in ("hétfő;24;0", "hétfő;-1;0", "hétfő;8;60", "hétfő;8;-1"):
        _raises(solution, sor)
