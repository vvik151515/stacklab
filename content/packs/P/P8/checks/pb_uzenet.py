"""P8 pb-uzenet: szűrés egy mező alapján, az üzenet egyben marad."""

# ruff: noqa: F821 - the check runner provides with_files


def _lines(text):
    return [line.strip() for line in with_files({"rendszer.log": text})[0].splitlines() if line.strip()]


def check_filter(solution, stdout):
    """csak a HIBA szintű sorok, a teljes üzenettel"""
    got = _lines("07:00 fw01 INFO Rendben\n07:05 fw01 HIBA Nem jött válasz a db02 géptől\n07:09 db02 HIBA Leállt\n")
    want = ["fw01: Nem jött válasz a db02 géptől", "db02: Leállt"]
    assert got == want, f"{want} kellene, ez jött: {got}"


def check_word(solution, stdout):
    """a HIBA szó csak az üzenetben"""
    got = _lines("07:00 fw01 INFO Elhárult a HIBA\n07:01 HIBA INFO Ez a gép neve\n")
    assert got == [], f"egyik sor szintje sem HIBA, mégis ez jelent meg: {got}"
