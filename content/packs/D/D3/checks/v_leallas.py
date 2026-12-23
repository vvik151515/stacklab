"""D3 v-leallas: gépenként az összes állásidő."""

# ruff: noqa: F821 - the check runner provides ends_with


def _lines(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def _case(text, want):
    out, _, left = ends_with({"esemenyek.txt": text})
    assert not left, f"{text!r}: a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    assert _lines(out) == want, f"{text!r}: {want} kellene, ez jött: {_lines(out)}"


def check_given(solution, stdout):
    """a mellékelt fájl"""
    rows = ["2026-03-28T23:40:00+01:00;web01;LEÁLLT", "2026-03-29T06:10:00+02:00;web01;ELINDULT", "2026-03-28T21:10:00-04:00;db01;LEÁLLT", "2026-03-29T04:00:00;db01;ELINDULT"]
    _case("\n".join(rows) + "\n", [f"Hibás sor (4): {rows[3]}", "db01: 0 perc, áll 2026-03-29 03:10 óta", "web01: 330 perc"])


def check_order(solution, stdout):
    """a sorok nem időrendben állnak, és az eltolások különböznek"""
    text = "2026-05-02T10:30:00+02:00;a1;ELINDULT\n2026-05-02T17:00:00+09:00;a1;LEÁLLT\n"
    _case(text, ["a1: 30 perc"])
    text = "2026-05-02T10:00:00Z;a1;ELINDULT\n2026-05-01T09:00:00Z;a1;LEÁLLT\n2026-05-03T00:20:00+02:00;a1;ELINDULT\n2026-05-02T22:00:00Z;a1;LEÁLLT\n"
    _case(text, ["a1: 1520 perc"])


def check_repeated(solution, stdout):
    """ismételt LEÁLLT és magányos ELINDULT"""
    text = "2026-05-02T08:00:00Z;b;ELINDULT\n2026-05-02T09:00:00Z;b;LEÁLLT\n2026-05-02T09:20:00Z;b;LEÁLLT\n2026-05-02T10:00:00Z;b;ELINDULT\n2026-05-02T10:30:00Z;b;ELINDULT\n"
    _case(text, ["b: 60 perc"])
    _case("2026-05-02T08:00:00Z;c;ELINDULT\n", ["c: 0 perc"])


def check_still_down(solution, stdout):
    """ami még áll: budapesti idő szerint, az összegen kívül"""
    text = "2026-01-02T08:00:00Z;d;LEÁLLT\n2026-01-02T08:45:00Z;d;ELINDULT\n2026-01-02T23:30:00Z;d;LEÁLLT\n2026-01-02T23:50:00Z;d;LEÁLLT\n"
    _case(text + "2026-07-02T23:30:00Z;e;LEÁLLT\n", ["d: 45 perc, áll 2026-01-03 00:30 óta", "e: 0 perc, áll 2026-07-03 01:30 óta"])


def check_bad(solution, stdout):
    """hibás sorok"""
    bad = ["2026-05-02T08:00:00Z;x", "reggel;x;LEÁLLT", "2026-05-02T08:00:00;x;LEÁLLT", "2026-05-02T08:00:00Z;x;ÁLL", "2026-05-02T08:00:00Z;x;LEÁLLT;1"]
    text = "\n".join([*bad, "", "2026-05-02T08:00:00Z;f;LEÁLLT", "2026-05-02T08:01:00Z;f;ELINDULT"]) + "\n"
    _case(text, [f"Hibás sor ({k}): {row}" for k, row in enumerate(bad, 1)] + ["f: 1 perc"])
    _case("", [])


def check_missing(solution, stdout):
    """nincs esemenyek.txt"""
    out, _, left = ends_with({})
    assert left.strip() == "Nincs esemenyek.txt.", f"'Nincs esemenyek.txt.' üzenettel kellene leállnia, ez jött: {left or out!r}"
