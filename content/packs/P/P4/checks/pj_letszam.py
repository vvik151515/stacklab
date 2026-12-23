"""P4 pj-letszam: létszámfigyelő, csak a kiírtak alapján."""

STDIN = "20\n+3\n+18\n-2\n\n"


def _run(*lines):
    text = "".join(f"{x}\n" for x in [*lines, ""])
    try:
        return run_program(text)  # noqa: F821 - the check runner provides it
    except AssertionError:
        raise
    except Exception as exc:
        raise AssertionError(f"a {list(lines)} bemenetnél leáll: {type(exc).__name__}: {exc}") from None


def _has(out, lines, *texts):
    for text in texts:
        assert text in out, f"{list(lines)} után ennek is meg kellene jelennie: {text!r}. A kimenet: {out!r}"


def _end(out, lines, most, refused, left):
    _has(out, lines, f"Legtöbben egyszerre: {most}", f"Elutasítva: {refused} fő", f"Bent maradt: {left}")


def check_in_out(solution, stdout):
    """be- és kilépés: a létszám követi"""
    lines = ("20", "+3", "+12", "-5")
    out = _run(*lines)
    _has(out, lines, "Bent: 3", "Bent: 15", "Bent: 10")
    _end(out, lines, 15, 0, 10)
    lines = ("5", "+4", "-3")  # kimenni akkor is lehet, ha ugyanennyien már nem férnének be
    _end(_run(*lines), lines, 4, 0, 1)


def check_full(solution, stdout):
    """ha nem fér be az egész csoport, senki nem lép be"""
    lines = ("10", "+8", "+3", "+2")
    out = _run(*lines)
    _has(out, lines, "MEGTELT, szabad hely: 2", "Bent: 10")
    _end(out, lines, 10, 3, 10)


def check_refused_people(solution, stdout):
    """az elutasított emberek száma adódik össze, nem a csoportoké"""
    lines = ("5", "+4", "+6", "+2")
    _end(_run(*lines), lines, 4, 8, 4)


def check_too_many_leave(solution, stdout):
    """nem mehet ki több ember, mint ahány bent van"""
    lines = ("10", "+4", "-5", "-4")
    out = _run(*lines)
    _has(out, lines, "HIBÁS ADAT, bent: 4", "Bent: 0")
    _end(out, lines, 4, 0, 0)


def check_unknown(solution, stdout):
    """értelmezhetetlen sor: Nem értem, és nem változik semmi"""
    for line in ("7", "73", "*2", "+", "-", "+két", "be 3", "+0", "+-2"):
        lines = ("10", "+4", line)
        out = _run(*lines)
        _has(out, lines, "Nem értem")
        _end(out, lines, 4, 0, 4)


def check_capacity(solution, stdout):
    """a befogadóképességet addig kérdezi, amíg legalább 1 nem lesz"""
    lines = ("sok", "0", "-3", "6", "+7", "+6")
    out = _run(*lines)
    _has(out, lines, "MEGTELT, szabad hely: 6")
    _end(out, lines, 6, 7, 6)
    lines = ("1", "+1", "+1")
    _end(_run(*lines), lines, 1, 1, 1)


def check_nobody(solution, stdout):
    """ha senki nem jön, akkor is van összesítés"""
    _end(_run("10"), ("10",), 0, 0, 0)
