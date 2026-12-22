"""P2 pj-monitor: bekért adatok, formázott jelentés."""

import re

def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))  # noqa: F821 - the check runner provides it


def _numbers(text):
    return re.findall(r"\d+(?:\.\d+)?", text.replace(",", "."))


STDIN = "web01\n500\n365\n16384\n12288\n1234567\n"


def check_name(solution, stdout):
    """a név nagybetűvel, szóközök nélkül"""
    out = _run("  db02 ", 1000, 125, 8192, 2048, 3661)
    assert "DB02" in out, "a '  db02 ' névből DB02 legyen a jelentésben"


def check_numbers(solution, stdout):
    """web01: 73.0%, 125.73 GiB, 75.0%"""
    got = _numbers(stdout)
    for value, what in (("73.0", "a lemez foglaltsága"), ("125.73", "a szabad hely GiB-ban"), ("75.0", "a memória foglaltsága")):
        assert value in got, f"{what} {value} kellene; ezek a számok jelentek meg: {got}"


def check_uptime(solution, stdout):
    """az üzemidő alakja: 14 nap 06:56"""
    assert "14 nap 06:56" in stdout, "az 1234567 másodperc alakja '14 nap 06:56'"
    assert "0 nap 01:01" in _run("db02", 1000, 125, 8192, 2048, 3661), "a 3661 másodperc alakja '0 nap 01:01'"


def check_other(solution, stdout):
    """más adatokkal és szóközökkel is jó"""
    got = _numbers(_run("db02", " 1000 ", "125 ", " 8192", 2048, 3661))
    for value in ("12.5", "814.91", "25.0"):
        assert value in got, f"1000 GB, 125 foglalt, 8192 MiB, 2048 foglalt esetén a {value} is kell; ez jött: {got}"
