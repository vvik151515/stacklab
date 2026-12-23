"""P10 pb-negyhiba: a javított JSON-szöveg tartalma."""

import json

# ruff: noqa: F821 - the check runner provides run_with
WANT = {"nev": "Kék Kávézó", "nyitva": True, "asztalok": [4, 4, 2], "wifi": None}


def check_valid(solution, stdout):
    """a szöveg szabályos, és minden adat megmaradt"""
    try:
        got = json.loads(solution.szoveg)
    except json.JSONDecodeError as exc:
        raise AssertionError(f"a szoveg még nem szabályos JSON: {exc}") from None
    missing = [key for key in WANT if key not in got]
    assert not missing, f"ezek a kulcsok kimaradtak: {missing}; javítani kell őket, nem törölni"
    for key, value in WANT.items():
        assert got[key] == value and type(got[key]) is type(value), f"{key}: {value!r} kellene, de {got[key]!r} lett"


def check_printed(solution, stdout):
    """a program többi része a régi"""
    assert stdout.strip() == "Kék Kávézó 10 szék", f"'Kék Kávézó 10 szék' kellene, ez jött: {stdout.strip()!r}"
