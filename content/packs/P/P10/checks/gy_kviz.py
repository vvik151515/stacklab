"""P10 gy-kviz: pontok összeadása egy JSON-ban tárolt állásban."""

import json

# ruff: noqa: F821 - the check runner provides with_files


def _round(pontok, fordulo):
    rows = "csapat,pont\n" + "".join(f"{cs},{p}\n" for cs, p in fordulo)
    return with_files({"pontok.json": pontok, "fordulo.csv": rows})


def _case(pontok, fordulo, want):
    out, after = _round(json.dumps(pontok), fordulo)
    lines = [f"{cs}. csapat: {p} pont" for cs, p in want]
    got = [line.strip() for line in out.splitlines() if line.strip()]
    assert got == lines, f"eddig: {pontok}, a forduló: {fordulo}; {lines} kellene, ez jött: {got}"
    return after["pontok.json"]


def check_given(solution, stdout):
    """a mellékelt forduló"""
    _case({"3": 14, "10": 9, "2": 11}, [(2, 8), (3, 5), (10, 10), (7, 6)], [(2, 19), (3, 19), (10, 19), (7, 6)])


def check_saved(solution, stdout):
    """a mentett állásban minden csapat egyszer szerepel"""
    text = _case({"3": 14}, [(3, 5), (4, 1)], [(3, 19), (4, 1)])
    pairs = json.loads(text, object_pairs_hook=lambda found: found)
    assert sorted(pairs) == [("3", 19), ("4", 1)], f"a pontok.json tartalma 3: 19 és 4: 1 kellene, ez van benne: {text}"


def check_rounds(solution, stdout):
    """három forduló egymás után"""
    state = "{}"
    for fordulo in ([(1, 5), (12, 3)], [(12, 4)], [(1, 1), (12, 2), (3, 9)]):
        out, after = _round(state, fordulo)
        state = after["pontok.json"]
    got = [line.strip() for line in out.splitlines() if line.strip()]
    want = ["3. csapat: 9 pont", "12. csapat: 9 pont", "1. csapat: 6 pont"]
    assert got == want, f"három forduló után {want} kellene, ez jött: {got}"
