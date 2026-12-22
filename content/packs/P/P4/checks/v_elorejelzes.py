"""P4 v-elorejelzes: mikor éri el a lemez a 90%-ot, és mikor telik meg."""

STDIN = "500\n365\n2\n"
FULL = "A lemez már tele van."
STILL = "A foglaltság nem nő, a lemez nem telik meg."
ALREADY = "A foglaltság már most legalább 90%."
NEVER = "Tíz éven belül nem telik meg."


def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))  # noqa: F821 - the check runner provides it


def _day90(day):
    return f"A 90%-ot a(z) {day}. napon éri el."


def _day_full(day):
    return f"A lemez a(z) {day}. napon telik meg."


def _expect(data, *want):
    out = _run(*data)
    told = "méret {}, foglalt {}, növekedés {}%".format(*data)
    for text in want:
        assert text in out, f"{told}: ezt vártam: {text!r}, de ez jött: {out.strip()!r}"
    for text in (FULL, STILL, ALREADY, NEVER, "napon éri el", "napon telik meg"):
        assert text not in out or any(text in x for x in want), f"{told}: ez itt nem igaz: {text!r}"


def check_days(solution, stdout):
    """500 GB, 365 GB, 2%: a 11. és a 16. nap"""
    _expect((500, 365, 2), _day90(11), _day_full(16))
    _expect((100, 45, 100), _day90(1), _day_full(2))


def check_exact(solution, stdout):
    """a pontosan elért méret már megtelés"""
    _expect((100, 50, 100), _day90(1), _day_full(1))


def check_not_growing(solution, stdout):
    """0% és negatív növekedés"""
    _expect((500, 365, 0), STILL)
    _expect((500, 365, -3), STILL)
    _expect((100, 95, 0), STILL)


def check_already(solution, stdout):
    """már most legalább 90%: a megtelés napja akkor is kell"""
    _expect((100, 90, 5), ALREADY, _day_full(3))
    _expect((100, 95, 5), ALREADY, _day_full(2))


def check_full(solution, stdout):
    """a tele lemez az első, növekedés nélkül is"""
    for growth in (0, 5):
        _expect((100, 100, growth), FULL)


def check_ten_years(solution, stdout):
    """tíz év a határ: a 3650. nap még belefér, a 3651. már nem"""
    _expect((int(1.01**3649.5), 1, 1), _day90(3639), _day_full(3650))
    _expect((int(1.01**3650.5), 1, 1), NEVER)
