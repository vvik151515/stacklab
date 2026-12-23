"""P1 gy-rendeles: a rendelés napja és az akkori szabad hely."""

# ruff: noqa: F821 - the check runner provides numbers and run_with


def _lines(out):
    return [" ".join(line.split()) for line in out.strip().splitlines()]


def _last_two(out, told, day, free):
    got = [float(n) for n in numbers(out)[-2:]]
    assert got[:1] == [day], f"{told} {day} nap múlva kell rendelni, a program szerint {got[0] if got else 'semmi'}"
    assert got[1:] == [free], f"{told} akkor {free} MB szabad, a program szerint {got[1]:g} MB"


def check_old_line(solution, stdout):
    """a régi sor megmaradt"""
    assert _lines(stdout)[:1] == ["Elég még: 15 teljes napig"], "az első sor maradjon: Elég még: 15 teljes napig"


def check_new_lines(solution, stdout):
    """a két új sor a kért formában"""
    want = ["Rendelés legkésőbb: 5 nap múlva", "Szabad hely akkor: 12500 MB"]
    assert _lines(stdout)[1:] == want, f"ezt a két új sort vártam: {want}; ez jött: {_lines(stdout)[1:]}"


def check_other_disk(solution, stdout):
    """más lemezzel is jó: 40000 MB szabad, naponta 1500 MB"""
    _, out = run_with({"szabad_mb": 40000, "napi_mb": 1500})
    _last_two(out, "40000 MB-nál és napi 1500 MB-nál", 16, 16000)


def check_other_delivery(solution, stdout):
    """más szállítási idővel is jó: 14 nap"""
    _, out = run_with(data={10: 14})
    _last_two(out, "14 napos szállításnál", 1, 17300)
