"""P1 pj-monitor: a kiírt számok, és hogy valóban számolja-e őket."""

import ast
import contextlib
import io
import re


def _numbers(text):
    return re.findall(r"\d+(?:\.\d+)?", text)


def check_percent(solution, stdout):
    """a lemez 73.0%-os, a memória 70.0%-os"""
    got = _numbers(stdout)
    assert "73.0" in got, "a lemez foglaltsága 73.0 (foglalt / méret * 100, egy tizedesre kerekítve)"
    assert "70.0" in got, "a memória foglaltsága 70.0, egy tizedesre kerekítve"


def check_free(solution, stdout):
    """a szabad hely 125.7 GiB"""
    got = _numbers(stdout)
    assert "135.0" not in got, "a 135.0 GB-ban van; a GiB-hoz 1024 ** 3-nal kell osztani"
    assert "125.7" in got, "a szabad hely 125.7 GiB, egy tizedesre kerekítve"


def check_uptime(solution, stdout):
    """az üzemidő 14 nap, 6 óra, 56 perc"""
    got = _numbers(stdout)
    for value, unit in (("14", "nap"), ("6", "óra"), ("56", "perc")):
        assert value in got or value.zfill(2) in got, f"az üzemidőben {value} {unit} van: a maradékból számolj tovább"


def check_computed(solution, stdout):
    """más adattal is jó: 450 000 000 000 foglalt bájtnál 90.0%"""
    with open(solution.__file__, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    changed = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and node.value == 365000000000:
            node.value, changed = 450000000000, changed + 1
    assert changed, "a foglalt hely (365000000000) egész számként szerepeljen a program elején, egy változóban"
    with contextlib.redirect_stdout(io.StringIO()) as out:
        exec(compile(tree, "solution.py", "exec"), {"__name__": "__main__"})
    got = _numbers(out.getvalue())
    assert "90.0" in got and "46.6" in got, (
        "ha a foglalt hely 450000000000, a jelentésben 90.0 % és 46.6 GiB kellene: a kiírt érték számítás eredménye legyen"
    )
