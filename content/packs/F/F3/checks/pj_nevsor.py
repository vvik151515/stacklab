"""F3 pj-nevsor: két forrásból összemásolt névsor tisztítása, csak a kiírtak alapján."""

STDIN = "Szabó Kálmán\nSzab\u00c3\u00b3 K\u00c3\u00a1lm\u00c3\u00a1n\nSZABÓ  KÁLMÁN\nŐri Örs\n\n"


def _broken(name):
    """Ahogy a régi program elrontotta."""
    return name.encode("utf-8").decode("latin-1")


def _run(names):
    text = "".join(f"{n}\n" for n in [*names, ""])
    try:
        return run_program(text)  # noqa: F821 - the check runner provides it
    except AssertionError:
        raise
    except Exception as exc:
        raise AssertionError(f"a {ascii(names)} neveknél leáll: {type(exc).__name__}: {exc}") from None


def _after(out, start):
    return [line[line.index(start) :].strip() for line in out.split("\n") if start in line]


def _line(out, text, names):
    start = text.split(":")[0] + ":"
    got = _after(out, start)
    assert got == [text], f"{ascii(names)} után ez a sor kellene: {text!r}, de ez lett: {got}"


def _members(out, want, names):
    """A 'Tagok:' sor előtti nevek. A kérdés szövege az első névvel egy sorba kerülhet, vagy külön sorban áll."""
    lines = []
    for line in out.split("\n"):
        if "Tagok:" in line:
            break
        if line.strip(" "):
            lines.append(line.strip(" "))
    told = f"{ascii(names)} után ezek a nevek kellenek, ebben a sorrendben: {want}, de ez jelent meg: {lines}"
    if len(lines) == len(want) + 1:
        assert not any(lines[0].endswith(name) for name in want), told
        lines = lines[1:]
    assert len(lines) == len(want), told
    assert all(line == name for line, name in zip(lines[1:], want[1:])), told
    assert not want or lines[0].endswith(want[0]), told


def check_example(solution, stdout):
    """a leírás négy sora: két tag marad"""
    names = ["Szabó Kálmán", _broken("Szabó Kálmán"), "SZABÓ  KÁLMÁN", "Őri Örs"]
    out = _run(names)
    _members(out, ["Szabó Kálmán", "Őri Örs"], names)
    for text in ("Tagok: 2", "Ismétlődés: 2", "Javítva: 1"):
        _line(out, text, names)


def check_repair(solution, stdout):
    """krikszkraksz: minden ékezetes betű helyreáll"""
    for name in ("Árvai Őzike", "Üveges Űrdöngő", "Nagy Éva", "Szíjj Zoé", "Dalmà Kiss", "Šárka Nová"):
        out = _run([_broken(name)])
        _members(out, [name], [_broken(name)])
        _line(out, "Javítva: 1", [_broken(name)])


def check_correct_names(solution, stdout):
    """a hibátlan név érintetlen, és nem számít javítottnak"""
    names = ["Kovács Éva", "André Müller", "Őri Örs", "Kiss Anna", "Ágh Öcsi"]
    out = _run(names)
    _members(out, names, names)
    _line(out, "Javítva: 0", names)
    _line(out, "Ismétlődés: 0", names)


def check_first_broken(solution, stdout):
    """az első előfordulás hibás, a kiírt név akkor is tiszta"""
    names = [_broken("Tóth Réka"), "Tóth Réka", _broken("Tóth Réka")]
    out = _run(names)
    _members(out, ["Tóth Réka"], names)
    for text in ("Tagok: 1", "Ismétlődés: 2", "Javítva: 2"):
        _line(out, text, names)


def check_decomposed(solution, stdout):
    """bontott ékezet: összevonva írja ki, és ismétlésnek látja"""
    names = ["E\u0301va Kis", "Éva Kis"]
    out = _run(names)
    _members(out, ["Éva Kis"], names)
    _line(out, "Ismétlődés: 1", names)


def check_spaces(solution, stdout):
    """szóközök: a nem törhető is"""
    names = ["  Nagy   Béla ", "Nagy\u00a0Béla", "Nagy Béla\u00a0"]
    out = _run(names)
    _members(out, ["Nagy Béla"], names)
    _line(out, "Tagok: 1", names)
    _line(out, "Javítva: 0", names)


def check_accents_matter(solution, stdout):
    """Kovacs és Kovács két különböző tag"""
    names = ["Kovács Ida", "Kovacs Ida"]
    _members(_run(names), names, names)


def check_too_long(solution, stdout):
    """Nem fér ki: a látható karakterek száma számít"""
    long_name = "Szentgyörgyi-Horváth Annamária"
    exact = "Szentgyörgyi-Tóth Annama"
    assert len(exact) == 24
    decomposed = "Sze\u0301p Vira\u0301gvo\u0308lgyi Do\u0301ra"
    names = [long_name, exact, _broken("Őszintébb-Tűzkő Örzsébet"), decomposed]
    out = _run(names)
    assert _after(out, "Nem fér ki:") == [f"Nem fér ki: {long_name} (30)"], (
        f"egyetlen 24 karakternél hosszabb név van, de ez jelent meg: {_after(out, 'Nem fér ki:')}"
    )


def check_empty(solution, stdout):
    """név nélkül is rendben véget ér"""
    out = _run([])
    for text in ("Tagok: 0", "Ismétlődés: 0", "Javítva: 0"):
        _line(out, text, [])
