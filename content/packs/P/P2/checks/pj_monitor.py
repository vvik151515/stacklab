"""P2 pj-monitor: bekért adatok, formázott jelentés."""

# ruff: noqa: F821 - the check runner provides run_program, shows
DISK, MEMORY, PERCENT = ("lemez", "tárhely", "disk"), ("memória", "memory", "ram"), ("%", "százalék")


def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))


def _report(out, disk, free, memory, told=""):
    shows(out, disk, told + "a lemez foglaltsága", PERCENT, DISK, MEMORY)
    shows(out, free, told + "a szabad hely", ("GiB",))
    shows(out, memory, told + "a memória foglaltsága", PERCENT, MEMORY, DISK)


STDIN = "web01\n500\n365\n16384\n12288\n1234567\n"


def check_name(solution, stdout):
    """a név nagybetűvel, szóközök nélkül"""
    out = _run("  db02 ", 1000, 125, 8192, 2048, 3661)
    assert "DB02" in out, "a '  db02 ' névből DB02 legyen a jelentésben"
    clean = _run("db02", 1000, 125, 8192, 2048, 3661)
    assert out == clean, "a név körüli szóközök a jelentésbe is bekerülnek: a '  db02 ' és a 'db02' ugyanazt adja"


def check_numbers(solution, stdout):
    """web01: 73.0%, 125.73 GiB, 75.0%"""
    _report(stdout, "73.0", "125.73", "75.0")


def check_uptime(solution, stdout):
    """az üzemidő alakja: 14 nap 06:56"""
    assert "-14 nap" not in stdout and "14 nap 06:56" in stdout, "az 1234567 másodperc alakja '14 nap 06:56'"
    assert "0 nap 01:01" in _run("db02", 1000, 125, 8192, 2048, 3661), "a 3661 másodperc alakja '0 nap 01:01'"


def check_other(solution, stdout):
    """más adatokkal és szóközökkel is jó"""
    out = _run("db02", " 1000 ", "125 ", " 8192", 1000, 3661)
    _report(out, "12.5", "814.91", "12.2", "1000 GB, 125 foglalt, 8192 MiB, 1000 foglalt: ")
