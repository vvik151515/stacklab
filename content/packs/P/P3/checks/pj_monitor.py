"""P3 pj-monitor: küszöbök, összesített állapot, szélső esetek."""

import re

STATES = ("KRITIKUS", "FIGYELEM", "OK")


def _lines(out):
    return [line.strip() for line in out.splitlines() if line.strip()]


def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))  # noqa: F821 - the check runner provides it


def _numbers(text):
    return re.findall(r"\d+(?:\.\d+)?", text.replace(",", "."))


def _state(text):
    return next((s for s in STATES if re.search(rf"\b{s}\b", text)), None)


STDIN = "web01\n500\n365\n16384\n12288\n1234567\n"


def _row(out, label):
    rows = [line for line in _lines(out) if label.lower() in line.lower()]
    # a kérdések is a kimenetben vannak, ezért az állapotot is tartalmazó sor számít
    return next((line for line in rows if _state(line)), "")


def _expect(answers, disk, memory, total):
    out = _run("web01", *answers, 90000)
    got = (_state(_row(out, "lemez")), _state(_row(out, "memória")), _state(_row(out, "állapot")))
    assert got == (disk, memory, total), (
        f"lemez {answers[1]}/{answers[0]}, memória {answers[3]}/{answers[2]}: lemez {disk}, memória {memory}, "
        f"Állapot {total} kellene, de ez lett: {got}"
    )


def check_ok(solution, stdout):
    """minden rendben: OK"""
    _expect((500, 365, 1000, 750), "OK", "OK", "OK")


def check_limits(solution, stdout):
    """a küszöbök két oldala: 79, 80, 89, 90"""
    _expect((100, 79, 100, 10), "OK", "OK", "OK")
    _expect((100, 80, 100, 10), "FIGYELEM", "OK", "FIGYELEM")
    _expect((100, 89, 100, 10), "FIGYELEM", "OK", "FIGYELEM")
    _expect((100, 90, 100, 10), "KRITIKUS", "OK", "KRITIKUS")
    _expect((100, 10, 100, 79), "OK", "OK", "OK")
    _expect((100, 10, 100, 80), "OK", "FIGYELEM", "FIGYELEM")
    _expect((100, 10, 100, 89), "OK", "FIGYELEM", "FIGYELEM")
    _expect((100, 10, 100, 90), "OK", "KRITIKUS", "KRITIKUS")


def check_worse(solution, stdout):
    """az összesített állapot a súlyosabbik"""
    _expect((100, 85, 100, 95), "FIGYELEM", "KRITIKUS", "KRITIKUS")
    _expect((100, 10, 100, 85), "OK", "FIGYELEM", "FIGYELEM")


def check_zero(solution, stdout):
    """0 méretnél 0.0, leállás nélkül"""
    try:
        out = _run("web01", 0, 0, 0, 0, 90000)
    except ZeroDivisionError:
        out = None
    assert out is not None, "0 méretnél nullával oszt a program: az osztás előtt vizsgáld meg a méretet"
    assert _numbers(out).count("0.0") >= 2, "0 méretnél a lemez és a memória foglaltsága is 0.0 legyen"


def check_name(solution, stdout):
    """üres név: ISMERETLEN"""
    assert "ISMERETLEN" in _run("", 100, 10, 100, 10, 90000), "üres névnél ISMERETLEN jelenjen meg"


def check_restart(solution, stdout):
    """újraindulás: csak 10 percnél rövidebb üzemidőnél"""
    assert "újraindult" in _run("web01", 100, 10, 100, 10, 599), "599 másodpercnél kell az 'újraindult' megjegyzés"
    assert "újraindult" not in _run("web01", 100, 10, 100, 10, 600), "600 másodperc már 10 perc, ott nem kell megjegyzés"
