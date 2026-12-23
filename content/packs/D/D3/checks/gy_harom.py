"""D3 gy-harom: három írásmód, egy időrend, budapesti idő szerint."""

# ruff: noqa: F821 - the check runner provides ends_with


def _lines(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def _case(text, want):
    out, _, left = ends_with({"mozgasok.txt": text})
    assert not left, f"{text!r}: a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    assert _lines(out) == want, f"{text!r}: {want} kellene, ez jött: {_lines(out)}"


def check_given(solution, stdout):
    """a mellékelt fájl"""
    rows = ["bolt|2026-03-28T23:40:00+01:00|3 doboz ki", "iroda|29.03.2026 03:10|2 doboz be", "web|1774738800|1 doboz ki", "raktar|2026-03-29T01:00:00+01:00|4 doboz be"]
    rows += ["bolt|2026-03-29T01:00:00|5 doboz ki", "iroda|28.03.2026 22:15|1 doboz be"]
    want = [f"Hibás sor (4): {rows[3]}", f"Hibás sor (5): {rows[4]}", "2026-03-28 22:15 iroda: 1 doboz be", "2026-03-28 23:40 bolt: 3 doboz ki"]
    _case("\n".join(rows) + "\n", [*want, "2026-03-29 00:00 web: 1 doboz ki", "2026-03-29 03:10 iroda: 2 doboz be"])


def check_offsets(solution, stdout):
    """a bolt eltolása bármi lehet, a kiírás mindig budapesti"""
    text = "bolt|2026-07-10T09:00:00+09:00|a\nbolt|2026-07-10T00:30:00Z|b\nbolt|2026-01-10T00:30:00-05:00|c\n"
    _case(text, ["2026-01-10 06:30 bolt: c", "2026-07-10 02:00 bolt: a", "2026-07-10 02:30 bolt: b"])


def check_night(solution, stdout):
    """az óraátállítás éjszakája: az iroda helyi ideje és a web pillanata"""
    text = "iroda|29.03.2026 03:00|a\nweb|1774745999|b\niroda|29.03.2026 01:59|c\n"
    _case(text, ["2026-03-29 01:59 iroda: c", "2026-03-29 01:59 web: b", "2026-03-29 03:00 iroda: a"])
    _case("web|1784016000|nyár\niroda|14.07.2026 09:59|előtte\n", ["2026-07-14 09:59 iroda: előtte", "2026-07-14 10:00 web: nyár"])


def check_bad(solution, stdout):
    """minden hibás sor megjelenik, a jók ettől még kiíródnak"""
    bad = ["bolt|28.03.2026 10:00|x", "iroda|2026-03-28T10:00:00+01:00|x", "web|tegnap|x", "iroda|30.02.2026 10:00|x", "bolt|2026-03-28T10:00:00+01:00", "web|1|2|3"]
    _case("\n".join([*bad, "web|1767222000|jó"]) + "\n", [f"Hibás sor ({k}): {row}" for k, row in enumerate(bad, 1)] + ["2026-01-01 00:00 web: jó"])
