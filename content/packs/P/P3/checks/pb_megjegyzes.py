"""P3 pb-megjegyzes: üres vagy csupa szóköz bemenet."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "  lemezcsere este \n"


def _expect(text, want):
    out = run_program(f"{text}\n")
    assert f"Rögzítve: {want}" in out, f"{text!r} után ezt vártam: 'Rögzítve: {want}', de ez jött: {out.strip()!r}"


def check_text(solution, stdout):
    """van megjegyzés: a szélső szóközök nélkül jelenik meg"""
    _expect("  lemezcsere este ", "lemezcsere este")


def check_empty(solution, stdout):
    """üres vagy csupa szóköz: (nincs megjegyzés)"""
    _expect("", "(nincs megjegyzés)")
    _expect("    ", "(nincs megjegyzés)")


def check_zero(solution, stdout):
    """a 0 is megjegyzés"""
    _expect("0", "0")
