"""F1 pj-vizsgalo: az adatvizsgáló első változata, csak a kiírtak alapján."""

import re

STDIN = "4.7 GB\n1500000\nalma\n700 MiB\n\n"


def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))  # noqa: F821 - the check runner provides it


def _after(out, start):
    """Minden sor, amelyben a kezdet szerepel, a kezdettől a végéig (a kérdés szövege megelőzheti)."""
    return [line[line.index(start) :].strip() for line in out.splitlines() if start in line]


def _expect(size, start, want):
    got = _after(_run(size, ""), start)
    assert got == [want], f"erre a méretre: {size!r} ez a sor kellene: {want!r}, de ez lett: {got}"


def check_bytes(solution, stdout):
    """Bájt: a pontos méret, minden egységgel"""
    for size, want in (
        ("1500000", 1500000),
        ("4.7 GB", 4700000000),
        ("700 MiB", 734003200),
        ("3 kB", 3000),
        ("2 KiB", 2048),
        ("1 TB", 1000**4),
        ("1 TiB", 1024**4),
        ("12 B", 12),
    ):
        _expect(size, "Bájt:", f"Bájt: {want}")


def check_forms(solution, stdout):
    """kisbetű, tizedesvessző, több szóköz"""
    for size, want in (("4.7 gb", 4700000000), ("4,7 GB", 4700000000), ("  700    mib ", 734003200), ("5 KB", 5000)):
        _expect(size, "Bájt:", f"Bájt: {want}")


def check_units(solution, stdout):
    """Méret: ezres és 1024-es egységben"""
    for size, want in (
        ("4.7 GB", "4.70 GB = 4.38 GiB"),
        ("1000", "1.00 kB = 1000.00 B"),
        ("1024", "1.02 kB = 1.00 KiB"),
        ("512", "512.00 B = 512.00 B"),
        ("999", "999.00 B = 999.00 B"),
        ("5000 TB", "5000.00 TB = 4547.47 TiB"),
    ):
        _expect(size, "Méret:", f"Méret: {want}")


def check_disk(solution, stdout):
    """Lemezen: egész blokkok, felfelé kerekítve"""
    for size, want in (
        ("4.7 GB", "1147461 blokk, 4700000256 bájt"),
        ("4096", "1 blokk, 4096 bájt"),
        ("4097", "2 blokk, 8192 bájt"),
        ("1", "1 blokk, 4096 bájt"),
    ):
        _expect(size, "Lemezen:", f"Lemezen: {want}")


def check_transfer(solution, stdout):
    """Átvitel: bájtból bit, felfelé kerekítve"""
    for size, want in (("4.7 GB", 376), ("12.5 MB", 1), ("12500001", 2)):
        _expect(size, "Átvitel", f"Átvitel 100 Mbit/s vonalon: {want} s")


def check_unknown(solution, stdout):
    """érthetetlen sorra: Nem értem, és tovább kérdez"""
    for text in ("alma", "5 XB", "GB", "-3 MB", "5 GB extra"):
        try:
            out = _run(text, "2 kB", "")
        except Exception as exc:
            raise AssertionError(f"{text!r} után a program leáll: {type(exc).__name__}: {exc}") from None
        assert "Nem értem" in out, f"{text!r} után hiányzik a 'Nem értem' szöveg"
        assert _after(out, "Bájt:") == ["Bájt: 2000"], f"{text!r} után a '2 kB' sort még fel kell dolgozni"


def check_total(solution, stdout):
    """Összesen: a hibás sorok nélkül"""
    got = _after(stdout, "Összesen:")
    want = "Összesen: 3 méret, 5435503200 bájt"
    assert got == [want], f"ez a sor kellene: {want!r}, de ez lett: {got}"


def check_nothing(solution, stdout):
    """méret nélkül is rendben véget ér"""
    got = _after(_run(""), "Összesen:")
    assert got == ["Összesen: 0 méret, 0 bájt"], f"üres bevitelnél 'Összesen: 0 méret, 0 bájt' kellene, de ez lett: {got}"
