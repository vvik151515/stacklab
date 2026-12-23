"""P5 pj-monitor: ugyanaz a működés, függvényekre bontva."""

import ast
import re

# ruff: noqa: F821 - the check runner provides numbers, rounds_to and run_program
STATES = ("KRITIKUS", "FIGYELEM", "OK")


def _lines(out):
    return [line.strip() for line in out.splitlines() if line.strip()]


def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))


def _state(text):
    return next((s for s in STATES if re.search(rf"\b{s}\b", text)), None)


def _server(out, name):
    """A szerver sora: a neve és egy állapot is benne van."""
    return [line for line in _lines(out) if name in line and _state(line)]


def _percents(out, name, disk, memory):
    """A szerver sorában ott a két foglaltság, és nincsenek felcserélve."""
    lines = _lines(out)
    row = _server(out, name)[0]
    shown = numbers(row)
    places = []
    for what, value in (("lemez", disk), ("memória", memory)):
        found = [k for k, n in enumerate(shown) if rounds_to(n, value)]
        assert found, f"a {name} sorában a {what} foglaltsága {value:.1f} kellene, de ezek a számok vannak ott: {shown}"
        places.append(found[0])
    titles = [line.lower() for line in [row, *reversed(lines[: lines.index(row)])] if "lemez" in line.lower() and "mem" in line.lower()]
    swapped = bool(titles) and titles[0].index("lemez") > titles[0].index("mem")
    assert disk == memory or (places[0] > places[1]) == swapped, f"a {name} sorában a lemez és a memória foglaltsága fel van cserélve: {row!r}"


def _summary(out):
    found = re.search(r"OK:\s*(\d+),\s*FIGYELEM:\s*(\d+),\s*KRITIKUS:\s*(\d+)", out)
    return tuple(int(x) for x in found.groups()) if found else None


STDIN = "web01\n500\n365\n16384\n12288\ndb01\n1000\n500\n100\n96\nmail01\n100\n84\n100\n12\n\n"


def check_states(solution, stdout):
    """minden szerver sora a helyes állapottal"""
    for name, state in (("WEB01", "OK"), ("DB01", "KRITIKUS"), ("MAIL01", "FIGYELEM")):
        rows = _server(stdout, name)
        assert rows, f"nincs olyan sor, amelyben a {name} és az állapota is szerepel"
        assert _state(rows[0]) == state, f"a {name} állapota {state} kellene: {rows[0]!r}"


def check_percents(solution, stdout):
    """a két foglaltság minden szerver sorában"""
    for name, disk, memory in (("WEB01", 73, 75), ("DB01", 50, 96), ("MAIL01", 84, 12)):
        _percents(stdout, name, disk, memory)
    _percents(_run("gep1", 300, 100, 700, 600, ""), "GEP1", 100 / 3, 600 / 7)


def check_summary(solution, stdout):
    """összesítés: OK: 1, FIGYELEM: 1, KRITIKUS: 1"""
    assert _summary(stdout) == (1, 1, 1), "az összesítés alakja: 'OK: 1, FIGYELEM: 1, KRITIKUS: 1'"
    out = _run("a1", 100, 10, 100, 10, "a2", 100, 20, 100, 10, "a3", 100, 80, 100, 10, "")
    assert _summary(out) == (2, 1, 0), f"két OK és egy FIGYELEM szervernél (2, 1, 0) kellene, de ez lett: {_summary(out)}"


def check_edges(solution, stdout):
    """a küszöbök két oldala, a lemezre és a memóriára is: 79, 80, 89, 90"""
    for used, want in ((79, (1, 0, 0)), (80, (0, 1, 0)), (89, (0, 1, 0)), (90, (0, 0, 1))):
        for what, disk, memory in (("lemez", used, 10), ("memória", 10, used)):
            got = _summary(_run("web01", 100, disk, 100, memory, ""))
            assert got == want, f"{what} {used}%: az összesítés {want} kellene (OK, FIGYELEM, KRITIKUS), de ez lett: {got}"


def check_retry(solution, stdout):
    """hibás szám után újra ugyanazt kérdezi"""
    out = _run("web01", "sok", 100, "-5", "", 85, 100, "x", 10, "")
    assert _summary(out) == (0, 1, 0), "a 'sok', a '-5' és az üres válasz után ugyanazt a számot kell újra kérni"


def check_spaces(solution, stdout):
    """a válaszok körüli szóközök nem számítanak"""
    spaced = _run(" web01 ", " 100 ", " 85", "100 ", " 10 ", "  ")
    assert spaced == _run("web01", 100, 85, 100, 10, ""), "a szóközökkel beírt válaszokra más jelentés készül, mint nélkülük"


def check_nothing(solution, stdout):
    """szerver nélkül sem áll le hibával"""
    try:
        _run("")
    except Exception as exc:
        raise AssertionError(f"üres bevitelnél a program leáll: {type(exc).__name__}: {exc}") from None


def check_fullest(solution, stdout):
    """a legtelibb lemez neve"""
    row = next((line for line in reversed(_lines(stdout)) if "legtelibb" in line.lower()), "")
    assert "MAIL01" in row, f"a legtelibb lemez a MAIL01 (84%); a 'legtelibb' szót tartalmazó sor: {row!r}"


def check_limits(solution, stdout):
    """0 méret és a teljesnél több foglalt hely nem fogadható el"""
    out = _run("web01", 0, 100, 150, 85, 0, 100, 200, 10, "")
    assert _summary(out) == (0, 1, 0), "a 0 méret és a méretnél nagyobb foglalt érték után újra kell kérdezni"
    assert _summary(_run("tele", 100, 100, 100, 100, "")) == (0, 0, 1), "a pontosan tele lemez (100/100) érvényes adat"
    assert _summary(_run("kicsi", 1, 0, 1, 0, "")) == (1, 0, 0), "az 1-es méret és a 0 foglalt hely érvényes adat"


def _tree(solution):
    with open(solution.__file__, encoding="utf-8") as f:
        return ast.parse(f.read())


def check_no_repeat(solution, stdout):
    """a bekérés kódja egyszer szerepel"""
    calls = [n for n in ast.walk(_tree(solution)) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "input"]
    assert len(calls) <= 2, f"az input {len(calls)} helyen szerepel: a számok bekérése egyetlen függvény legyen"


def check_functions(solution, stdout):
    """legalább három függvény ad vissza értéket, global nélkül"""
    tree = _tree(solution)
    giving = [
        f.name
        for f in ast.walk(tree)
        if isinstance(f, ast.FunctionDef) and any(isinstance(n, ast.Return) and n.value for n in ast.walk(f))
    ]
    assert len(giving) >= 3, f"legalább három értéket visszaadó függvény kell, most ennyi van: {giving}"
    assert not any(isinstance(n, ast.Global) for n in ast.walk(tree)), "global helyett paraméter és return kell"
