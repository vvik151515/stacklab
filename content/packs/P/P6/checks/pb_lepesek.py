"""P6 pb-lepesek: négy összesítés egy listából."""

# ruff: noqa: F821 - the check runner provides run_with


def _lines(out):
    return [line.strip() for line in out.splitlines() if line.strip()]


def check_sample(solution, stdout):
    """a hét napja: 54750, 12050, 4 nap, nem"""
    want = ["Összesen: 54750", "Legjobb: 12050", "Megvolt: 4 nap", "Mindig megvolt: nem"]
    assert _lines(stdout) == want, f"ez a négy sor kellene: {want}; ez jött: {_lines(stdout)}"


def check_always(solution, stdout):
    """minden nap megvolt, egyszer éppen a céllal"""
    out = run_with({"napok": [8000, 9000, 8500], "cel": 8000})[1]
    want = ["Összesen: 25500", "Legjobb: 9000", "Megvolt: 3 nap", "Mindig megvolt: igen"]
    assert _lines(out) == want, f"a [8000, 9000, 8500] napokra ez kellene: {want}; ez jött: {_lines(out)}"


def check_never(solution, stdout):
    """egyszer sem volt meg"""
    out = run_with({"napok": [100, 300, 200], "cel": 5000})[1]
    want = ["Összesen: 600", "Legjobb: 300", "Megvolt: 0 nap", "Mindig megvolt: nem"]
    assert _lines(out) == want, f"a [100, 300, 200] napokra ez kellene: {want}; ez jött: {_lines(out)}"
