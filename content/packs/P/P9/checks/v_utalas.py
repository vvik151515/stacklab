"""P9 v-utalas: mindent vagy semmit."""

# ruff: noqa: F821 - the check runner provides ends_with


def _run(balance, transfers, log=None):
    given = {"egyenleg.txt": balance, "utalasok.txt": transfers, "naplo.txt": log}
    given = {name: text for name, text in given.items() if text is not None}
    out, after, left = ends_with(given)
    after = {name: text.replace("\r\n", "\n") for name, text in after.items()}
    return [line.strip() for line in out.splitlines() if line.strip()], left.strip(), after, given


def _stops(balance, transfers, rows, *messages):
    out, left, after, given = _run(balance, transfers, "régi: 1\n")
    what = f"egyenleg {balance!r}, utalások {transfers!r}"
    assert after == given, f"{what}: a leállás után egyik fájl sem változhat, most ez van a mappában: {after}"
    assert left in messages, f"{what}: {messages[0]!r} üzenettel kell leállnia; ez jött: {left or out!r}"
    assert out == rows, f"{what}: a képernyőn {rows} kellene, ez jött: {out}"


def _done(balance, transfers, log, new, new_log):
    out, left, after, _ = _run(balance, transfers, log)
    what = f"egyenleg {balance!r}, utalások {transfers!r}"
    assert not left, f"{what}: minden utalás végrehajtható, a program mégis leállt ezzel: {left!r}"
    assert out == [f"Új egyenleg: {new}"], f"{what}: a képernyőn csak 'Új egyenleg: {new}' kellene, ez jött: {out}"
    assert after.get("egyenleg.txt", "").strip() == str(new), f"{what}: az egyenleg.txt tartalma {new} kellene, ez lett: {after.get('egyenleg.txt')!r}"
    assert after.get("naplo.txt") == new_log, f"{what}: a naplo.txt tartalma {new_log!r} kellene, ez lett: {after.get('naplo.txt')!r}"


def check_missing(solution, stdout):
    """hiányzó fájlok"""
    _stops(None, "A;1\n", [], "Nincs egyenleg.txt.")
    _stops("10\n", None, [], "Nincs utalasok.txt.")
    _stops(None, None, [], "Nincs egyenleg.txt.", "Nincs utalasok.txt.")


def check_balance(solution, stdout):
    """hibás egyenleg"""
    _stops("sok\n", "A;1\n", [], "Hibás egyenleg.")
    _stops("", "A;1\n", [], "Hibás egyenleg.")


def check_bad_rows(solution, stdout):
    """minden hibás sor megjelenik, és nem történik semmi"""
    _stops("100\n", "A;5\nKati;sok\n", ["2. sor hibás: Kati;sok"], "1 hibás sor, nem történt utalás.")
    text = "A;5\n\nB;0\nC;-7\nD\nE;1;2\nF;1.5\nG;6\n"
    rows = ["3. sor hibás: B;0", "4. sor hibás: C;-7", "5. sor hibás: D", "6. sor hibás: E;1;2", "7. sor hibás: F;1.5"]
    _stops("100\n", text, rows, "5 hibás sor, nem történt utalás.")


def check_cover(solution, stdout):
    """nincs elég fedezet"""
    _stops("100\n", "A;60\nB;41\n", [], "Nincs elég fedezet.")


def check_done(solution, stdout):
    """végrehajtott utalások"""
    _done("100000\n", "Kati;12000\n\nBence;8000\n", None, 80000, "Kati: 12000\nBence: 8000\n")
    _done("100", "A;60\nB;40", "régi: 1\n", 0, "régi: 1\nA: 60\nB: 40\n")
    _done("10\n", "A;1\n", None, 9, "A: 1\n")
