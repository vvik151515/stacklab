"""P1 v-jelentes: foglaltság, szabad hely, és meddig elég."""

UNITS = (("a foglaltság", ("%", "százalék")), ("a szabad hely", ("GiB",)), ("a teljes napok száma", ("nap",)), ("a töredék nap", ("óra", "órá")))


def _expect(out, values, told):
    for value, (what, units) in zip(values, UNITS):
        shows(out, value, told + what, units)  # noqa: F821 - the check runner provides it


def check_report(solution, stdout):
    """76.5%, 437.7 GiB, 52 nap és 5.3 óra"""
    _expect(stdout, ("76.5", "437.7", "52", "5.3"), "")


def check_other_data(solution, stdout):
    """más foglaltsággal is jó: 1 900 000 000 000 bájt"""
    _, out = run_with(data={1530000000000: 1900000000000})  # noqa: F821 - the check runner provides it
    _expect(out, ("95.0", "93.1", "11", "2.7"), "ha a foglalt hely 1900000000000, ")
