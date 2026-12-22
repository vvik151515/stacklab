"""P2 v-jelentes: bekért adatokból igazított jelentés."""

STDIN = "  web01 \n500 GB\n365\n"


def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))  # noqa: F821 - the check runner provides it


def _expect(out, *rows):
    lines = [line.rstrip() for line in out.splitlines()]
    for row in rows:
        assert any(line.endswith(row) for line in lines), f"ezt a sort vártam: {row!r}; ez jött: {lines}"


def check_report(solution, stdout):
    """web01, 500 GB, 365: 73.0% és 125.73 GiB"""
    _expect(stdout, "Szerver:    WEB01", "Foglaltság: 73.0%", "Szabad:     125.73 GiB")


def check_other_data(solution, stdout):
    """más adatokkal, „GB” végű foglalt hellyel is jó"""
    _expect(_run("Db-02", "2000", " 500 GB "), "Szerver:    DB-02", "Foglaltság: 25.0%", "Szabad:     1396.98 GiB")
