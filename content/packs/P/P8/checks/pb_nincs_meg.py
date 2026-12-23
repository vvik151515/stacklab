"""P8 pb-nincs-meg: útvonal az aktuális mappából, és az elveszett első sor."""

# ruff: noqa: F821 - the check runner provides with_files and numbers


def _count(rows):
    out, _ = with_files({"adatok/homerseklet.txt": "".join(f"{t}\n" for t in rows)})
    return numbers(out)


def check_original(solution, stdout):
    """a mellékelt fájlban négy mérés van"""
    assert numbers(stdout) == ["4"], f"4 kellene, ez jött: {stdout.strip()!r}"


def check_other(solution, stdout):
    """más hosszúságú fájl"""
    for rows in ([5], [5, 6], [1, 2, 3, 4, 5, 6, 7]):
        got = _count(rows)
        assert got == [str(len(rows))], f"{len(rows)} mérésnél a program ezt írja: {got}"
