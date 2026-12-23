"""P1 pj-monitor: a kiírt számok, a feliratuk, és hogy valóban számolja-e őket."""

# ruff: noqa: F821 - the check runner provides numbers, run_with and shows
DISK = ("lemez", "tárhely", "disk", "háttértár", "merevlemez")
MEMORY = ("memória", "memory", "ram")
PERCENT = ("%", "százalék")


def check_percent(solution, stdout):
    """a lemez 73.0%-os, a memória 70.0%-os"""
    shows(stdout, "73.0", "a lemez foglaltsága", PERCENT, DISK, MEMORY)
    shows(stdout, "70.0", "a memória foglaltsága", PERCENT, MEMORY, DISK)


def check_free(solution, stdout):
    """a szabad hely 125.7 GiB"""
    assert "135.0" not in numbers(stdout), "a 135.0 GB-ban van; a GiB-hoz 1024 ** 3-nal kell osztani"
    shows(stdout, "125.7", "a szabad hely", ("GiB",))


def check_uptime(solution, stdout):
    """az üzemidő 14 nap, 6 óra, 56 perc"""
    for value, unit in (("14", "nap"), ("6", "óra"), ("56", "perc")):
        shows(stdout, value, f"az üzemidőben a {unit}", (unit,))


def check_name(solution, stdout):
    """a szerver neve is ott van"""
    assert "web01" in stdout.lower(), "a jelentésből derüljön ki, melyik szerverről szól: írd ki a nevét (web01)"


def check_computed(solution, stdout):
    """más adattal is jó: 450 000 000 000 foglalt bájtnál 90.0%"""
    _, out = run_with(data={365000000000: 450000000000})
    told = "ha a foglalt hely 450000000000, "
    shows(out, "90.0", told + "a lemez foglaltsága", PERCENT, DISK, MEMORY)
    shows(out, "46.6", told + "a szabad hely", ("GiB",))
