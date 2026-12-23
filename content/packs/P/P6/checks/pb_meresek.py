"""P6 pb-meresek: a mezőkből számok lesznek."""

# ruff: noqa: F821 - the check runner provides run_with


def check_sample(solution, stdout):
    """a legnagyobb mérés 100"""
    assert stdout.strip() == "Legnagyobb: 100", f"'Legnagyobb: 100' kellene, ez jött: {stdout.strip()!r}"


def check_other(solution, stdout):
    """más mérésekkel, negatívval is"""
    for text, want in (("5;40;300;29", 300), ("-20;-3;-100", -3), ("7", 7), ("88;1000;9", 1000)):
        got = run_with({"szoveg": text})[1].strip()
        assert got == f"Legnagyobb: {want}", f"a {text!r} szövegre 'Legnagyobb: {want}' kellene, ez jött: {got!r}"
