"""F2 pj-vizsgalo: az adatvizsgáló második változata, csak a kiírtak alapján."""

STDIN = "szám 1000\n4.7 GB\nszám alma\nszám 0xC8\n\n"


def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))  # noqa: F821 - the check runner provides it


def _after(out, start):
    """Minden sor, amelyben a kezdet szerepel, a kezdettől a végéig (a kérdés szövege megelőzheti)."""
    return [line[line.index(start) :].strip() for line in out.splitlines() if start in line]


def _expect(entry, start, want):
    got = _after(_run(entry, ""), start)
    assert got == [f"{start} {want}"], f"{entry!r} után ez a sor kellene: '{start} {want}', de ez lett: {got}"


def check_forms(solution, stdout):
    """Tízes: mindhárom írásmód ugyanazt a számot adja"""
    for entry, want in (
        ("szám 200", 200),
        ("szám 0b11001000", 200),
        ("szám 0xC8", 200),
        ("szám 0xc8", 200),
        ("szam 7", 7),
        ("SZÁM 0XFF", 255),
        ("szám   0", 0),
    ):
        _expect(entry, "Tízes:", want)


def check_binary(solution, stdout):
    """Kettes: egész bájtok, négyes csoportok"""
    for entry, want in (
        ("szám 1000", "0000 0011 1110 1000"),
        ("szám 200", "1100 1000"),
        ("szám 5", "0000 0101"),
        ("szám 0", "0000 0000"),
        ("szám 256", "0000 0001 0000 0000"),
        ("szám 65536", "0000 0001 0000 0000 0000 0000"),
    ):
        _expect(entry, "Kettes:", want)


def check_hex(solution, stdout):
    """Tizenhatos: bájtonként két nagybetűs jegy"""
    for entry, want in (("szám 1000", "03 E8"), ("szám 10", "0A"), ("szám 0", "00"), ("szám 3232235777", "C0 A8 01 01")):
        _expect(entry, "Tizenhatos:", want)


def check_little(solution, stdout):
    """Kicsi elöl: a bájtok fordítva, a bájtokon belül nem"""
    for entry, want in (("szám 1000", "E8 03"), ("szám 200", "C8"), ("szám 0x123456", "56 34 12")):
        _expect(entry, "Kicsi elöl:", want)


def check_signed(solution, stdout):
    """Előjelesen: a felső bit dönt, a bájtok száma szerint"""
    for entry, want in (
        ("szám 1000", 1000),
        ("szám 200", -56),
        ("szám 127", 127),
        ("szám 128", -128),
        ("szám 255", -1),
        ("szám 256", 256),
        ("szám 65535", -1),
        ("szám 0xFFF6", -10),
        ("szám 0", 0),
    ):
        _expect(entry, "Előjelesen:", want)


def check_unknown(solution, stdout):
    """hibás számra: Nem értem, és tovább kérdez"""
    for text in ("szám", "szám alma", "szám 0b12", "szám 0x", "szám -5", "szám 1.5", "szám 12 34", "szám 0xG1", "5 alma"):
        try:
            out = _run(text, "szám 9", "")
        except Exception as exc:
            raise AssertionError(f"{text!r} után a program leáll: {type(exc).__name__}: {exc}") from None
        assert "Nem értem" in out, f"{text!r} után hiányzik a 'Nem értem' szöveg"
        assert _after(out, "Tízes:") == ["Tízes: 9"], f"{text!r} után a 'szám 9' sort még fel kell dolgozni"


def check_sizes(solution, stdout):
    """a méretek úgy működnek, mint eddig"""
    for entry, start, want in (
        ("4.7 GB", "Bájt:", "4700000000"),
        ("4,7 gb", "Méret:", "4.70 GB = 4.38 GiB"),
        ("1000", "Méret:", "1.00 kB = 1000.00 B"),
        ("1024", "Méret:", "1.02 kB = 1.00 KiB"),
        ("5000 TB", "Méret:", "5000.00 TB = 4547.47 TiB"),
        ("4097", "Lemezen:", "2 blokk, 8192 bájt"),
        ("4.7 GB", "Átvitel", "100 Mbit/s vonalon: 376 s"),
        ("1", "Átvitel", "100 Mbit/s vonalon: 1 s"),
        ("300 kb", "Bájt:", "300000"),
        ("300 KB", "Bájt:", "300000"),
        ("3 kib", "Bájt:", "3072"),
        ("3 KIB", "Bájt:", "3072"),
        ("4.7 GB", "Átvitel 100 Mbit/s vonalon:", "376 s"),
    ):
        _expect(entry, start, want)
    assert "Nem értem" in _run("alma", ""), "az 'alma' sorra továbbra is 'Nem értem' kell"


def check_totals(solution, stdout):
    """a végén két összesítő sor"""
    for start, want in (("Összesen:", "1 méret, 4700000000 bájt"), ("Vizsgált számok:", "2")):
        got = _after(stdout, start)
        assert got == [f"{start} {want}"], f"ez a sor kellene: '{start} {want}', de ez lett: {got}"
    out = _run("")
    assert _after(out, "Vizsgált számok:") == ["Vizsgált számok: 0"], "üres bevitelnél 'Vizsgált számok: 0' kellene"
