"""I5a pj-szotar: ismeretlen szavak egy angol szövegből, csak a kiírtak alapján."""

KNOWN = "the is a if not and"
TEXT = ["If the separator is not found, an empty string is returned.", "The separator is omitted (see below)."]
STDIN = "\n".join([KNOWN, *TEXT, "", ""])


def _lines(known, *text):
    out = run_program("\n".join([known, *text, "", "vege vege vege", ""]))  # noqa: F821 - given by the check runner
    return [line.strip() for line in out.split("\n") if line.strip()]


def _expect(known, text, want):
    got = _lines(known, *text)
    # a prompt of input() may stand before the first line
    if got and got[0].endswith(want[0]) and not got[0].endswith(f"-{want[0]}"):
        got[0] = want[0]
    assert got == want, f"ismert szavak: {known!r}, szöveg: {text}; ez kellene: {want}, de ez lett: {got}"


def check_counts(solution, stdout):
    """darabszám szerint, azonosnál betűrendben"""
    _expect(KNOWN, TEXT, ["8 unknown words", "separator 2", *[f"{w} 1" for w in "below empty found omitted returned see string".split()]])


def check_header(solution, stdout):
    """egy szó, illetve egy sem"""
    _expect("one two", ["One TWO three."], ["1 unknown word", "three 1"])
    _expect("one two", ["One TWO, two!"], ["No unknown words"])
    _expect("One TWO", ["one two three"], ["1 unknown word", "three 1"])


def check_ten(solution, stdout):
    """legfeljebb tíz sor, de a fejlécben az összes szó száma"""
    words = [f"word{c}" for c in "abcdefghijkl"]
    _expect("the", [" ".join(words)], ["12 unknown words", *[f"{w} 1" for w in words[:10]]])


def check_edges(solution, stdout):
    """írásjelek a széleken, rövid szavak, kisbetű"""
    _expect("the", ["(List), list: LIST; no? to! ok... don't re-use"], ["3 unknown words", "list 3", "don't 1", "re-use 1"])
