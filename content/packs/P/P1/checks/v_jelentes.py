"""P1 v-jelentes: foglaltság, szabad hely, és meddig elég."""

import re


def _numbers(text):
    return re.findall(r"\d+(?:\.\d+)?", text)


def _expect(out, want, told):
    got = _numbers(out)
    for value, what in want:
        assert value in got, f"{told}{what}: {value} kellene, de a kiírt számok között ez nincs ott: {', '.join(got) or 'semmi'}"


def check_report(solution, stdout):
    """76.5%, 437.7 GiB, 52 nap és 5.3 óra"""
    _expect(stdout, (("76.5", "foglaltság"), ("437.7", "szabad hely GiB-ban"), ("52", "teljes napok"), ("5.3", "óra")), "")


def check_other_data(solution, stdout):
    """más foglaltsággal is jó: 1 900 000 000 000 bájt"""
    _, out = run_with(data={1530000000000: 1900000000000})  # noqa: F821 - the check runner provides it
    want = (("95.0", "foglaltság"), ("93.1", "szabad hely GiB-ban"), ("11", "teljes napok"), ("2.7", "óra"))
    _expect(out, want, "ha a foglalt hely 1900000000000, ")
