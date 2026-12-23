"""F3 pj-vizsgalo: az adatvizsgáló harmadik változata, csak a kiírtak alapján."""

STDIN = "szöveg Győr\nbájtok 47 79 F5 72\nszám 1000\n4.7 GB\nszöveg\n\n"


def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))  # noqa: F821 - the check runner provides it


def _after(out, start):
    """Minden sor, amelyben a kezdet szerepel, a kezdettől a végéig (a kérdés szövege megelőzheti)."""
    return [line[line.index(start) :].strip() for line in out.split("\n") if start in line]


def _expect(entry, start, want):
    got = _after(_run(entry, ""), start)
    assert got == [f"{start} {want}"], f"{ascii(entry)} után ez a sor kellene: '{start} {want}', de ez lett: {got}"


def check_characters(solution, stdout):
    """Karakterek: a sor végéig minden számít"""
    for entry, want in (
        ("szöveg Győr", 4),
        ("szoveg két szó", 7),
        ("SZÖVEG Őri", 3),
        ("szöveg ab ", 3),
        ("szöveg  ab", 3),
        ("szöveg ab\u00a0", 3),
        ("szöveg E\u0301va", 4),
    ):
        _expect(entry, "Karakterek:", want)


def check_points(solution, stdout):
    """Kódpontok: U+ és legalább négy jegy"""
    for entry, want in (("szöveg Győr", "U+0047 U+0079 U+0151 U+0072"), ("szöveg €", "U+20AC"), ("szöveg 😀", "U+1F600")):
        _expect(entry, "Kódpontok:", want)


def check_utf8(solution, stdout):
    """UTF-8: a bájtok és a számuk"""
    for entry, want in (("szöveg Győr", "47 79 C5 91 72 (5 bájt)"), ("szöveg 😀", "F0 9F 98 80 (4 bájt)"), ("szöveg a b", "61 20 62 (3 bájt)")):
        _expect(entry, "UTF-8:", want)


def check_hidden(solution, stdout):
    """Rejtett: láthatatlan és kombináló jelek"""
    for entry, want in (
        ("szöveg Győr", "nincs"),
        ("szöveg srv-db01\u200b", "U+200B"),
        ("szöveg ab\u00a0", "U+00A0"),
        ("szöveg \ufeffnév", "U+FEFF"),
        ("szöveg E\u0301v\u00ada", "U+0301 U+00AD"),
    ):
        _expect(entry, "Rejtett:", want)


def check_kind(solution, stdout):
    """Kódolás: ASCII, UTF-8 vagy nem UTF-8"""
    for entry, want in (
        ("bájtok 47 79 6F 72", "ASCII"),
        ("bájtok 47 79 C5 91 72", "UTF-8"),
        ("bájtok 47 79 F5 72", "nem UTF-8"),
        ("bajtok c5", "nem UTF-8"),
        ("bájtok 7F", "ASCII"),
        ("bájtok 80", "nem UTF-8"),
        ("BÁJTOK 91 C5", "nem UTF-8"),
    ):
        _expect(entry, "Kódolás:", want)


def check_reading(solution, stdout):
    """Szövegként: UTF-8 vagy cp1250 olvasat"""
    for entry, want in (
        ("bájtok 47 79 C5 91 72", "Győr"),
        ("bájtok 47 79 F5 72", "Győr"),
        ("bájtok 66 fb 74 e9 73", "fűtés"),
        ("bájtok 41", "A"),
    ):
        _expect(entry, "Szövegként:", want)


def check_unknown(solution, stdout):
    """hibás sorra: Nem értem, és tovább kérdez"""
    for text in ("szöveg", "bájtok", "bájtok 5", "bájtok 1FF", "bájtok ZZ", "bájtok 41 4", "szám alma", "szám", "szám 0x", "alma", "5 alma"):
        try:
            out = _run(text, "szöveg ok", "")
        except Exception as exc:
            raise AssertionError(f"{text!r} után a program leáll: {type(exc).__name__}: {exc}") from None
        assert "Nem értem" in out, f"{text!r} után hiányzik a 'Nem értem' szöveg"
        assert _after(out, "Karakterek:") == ["Karakterek: 2"], f"{text!r} után a 'szöveg ok' sort még fel kell dolgozni"


def check_earlier(solution, stdout):
    """a méretek és a számok úgy működnek, mint eddig"""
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
        ("szám 1000", "Kettes:", "0000 0011 1110 1000"),
        ("szám 0xC8", "Előjelesen:", "-56"),
        ("szám 128", "Előjelesen:", "-128"),
        ("szám 256", "Tizenhatos:", "01 00"),
        ("SZAM   7", "Tízes:", "7"),
    ):
        _expect(entry, start, want)


def check_totals(solution, stdout):
    """a végén három összesítő sor"""
    for start, want in (("Összesen:", "1 méret, 4700000000 bájt"), ("Vizsgált számok:", "1"), ("Vizsgált szövegek:", "2")):
        got = _after(stdout, start)
        assert got == [f"{start} {want}"], f"ez a sor kellene: '{start} {want}', de ez lett: {got}"
