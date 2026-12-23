"""D3 gy-hivaszona: valóban eltelt percek, a telefon helye szerint."""

# ruff: noqa: F821 - the check runner provides ends_with


def _lines(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def _case(text, want):
    out, _, left = ends_with({"hivasok.txt": text})
    assert not left, f"{text!r}: a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    assert _lines(out) == want, f"{text!r}: {want} kellene, ez jött: {_lines(out)}"


def check_old_rules(solution, stdout):
    """ami eddig jó volt, az marad"""
    text = "Kati;27.03.2026 23:50;28.03.2026 00:20\nAnna;28.03.2026 18:00;28.03.2026 18:40\nBence;28.03.2026 19:10\n\n"
    text += "Kati;29.03.2026 12:30;29.03.2026 12:10\nKati;30.03.2026 08:15;30.03.2026 09:00\n"
    bad = ["Hibás sor (3): Bence;28.03.2026 19:10", "Hibás sor (5): Kati;29.03.2026 12:30;29.03.2026 12:10"]
    _case(text, [*bad, "Kati: 75 perc", "Anna: 40 perc"])
    _case("Zita;28.03.2026 18:00;28.03.2026 18:00\n", ["Zita: 0 perc"])


def check_spring(solution, stdout):
    """budapesti hívás a márciusi átállításon át"""
    _case("Kati;28.03.2026 23:00;29.03.2026 04:00\n", ["Kati: 240 perc"])
    _case("Kati;28.03.2026 23:00;29.03.2026 04:00;Europe/Budapest\n", ["Kati: 240 perc"])


def check_autumn(solution, stdout):
    """budapesti hívás az októberi átállításon át"""
    _case("Kati;24.10.2026 23:00;25.10.2026 04:00\n", ["Kati: 360 perc"])


def check_places(solution, stdout):
    """más hely szabályai: Tokióban nincs átállítás, New Yorkban máskor van"""
    text = "Kati;02.04.2026 21:00;02.04.2026 21:25;Asia/Tokyo\nÁkos;28.03.2026 23:00;29.03.2026 04:00;Asia/Tokyo\n"
    text += "Bea;28.03.2026 23:00;29.03.2026 04:00;America/New_York\nCili;07.03.2026 23:00;08.03.2026 04:00;America/New_York\n"
    _case(text, ["Bea: 300 perc", "Ákos: 300 perc", "Cili: 240 perc", "Kati: 25 perc"])


def check_unknown(solution, stdout):
    """ismeretlen időzóna és túl sok mező: hibás sor, a program megy tovább"""
    rows = ["Kati;02.04.2026 21:00;02.04.2026 21:25;Tokió", "A;02.04.2026 21:00;02.04.2026 21:25;Asia/Tokyo;x"]
    _case("\n".join(rows) + "\nB;02.04.2026 21:00;02.04.2026 21:25\n", [f"Hibás sor ({k}): {row}" for k, row in enumerate(rows, 1)] + ["B: 25 perc"])
