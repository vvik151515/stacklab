"""P8 pb-letoltesek: fájlok számlálása kiterjesztés szerint."""

# ruff: noqa: F821 - the check runner provides with_files


def check_shown(solution, stdout):
    """a mellékelt mappa"""
    assert stdout.split("\n")[:2] == [".pdf: 2", ".txt: 1"], f"'.pdf: 2' és '.txt: 1' kellene, ez jött: {stdout!r}"


def check_other(solution, stdout):
    """más fájlok, kis- és nagybetűvel, rendezve"""
    names = ["a.zip", "b.JPG", "c.jpg", "d.Jpg", "e.tar.gz", "f.csv"]
    got = with_files({f"letoltesek/{name}": "x" for name in names})[0].splitlines()
    want = [".csv: 1", ".gz: 1", ".jpg: 3", ".zip: 1"]
    assert got == want, f"{want} kellene, ez jött: {got}"
