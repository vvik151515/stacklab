"""P6 v-megorzes: melyik mentés marad, és melyik törölhető."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


TEXT = "2026-12-14 a 410\n2026-12-21 b 430\n2026-11-30 c 395"
ROWS = [("2026-12-14", "a", 410), ("2026-12-21", "b", 430), ("2026-11-30", "c", 395)]
NEWEST = [ROWS[1], ROWS[0], ROWS[2]]


def check_read(solution, stdout):
    """mentesek: tuple-ök listája, egész számmal"""
    _eq(solution.mentesek(TEXT), ROWS, "mentesek(három sor)")


def check_split(solution, stdout):
    """megorzes: a legfrissebbek maradnak, a legfrissebbel kezdve"""
    for count in (0, 1, 2, 3, 10):
        keep, drop = solution.megorzes(list(ROWS), count)
        _eq((list(keep), list(drop)), (NEWEST[:count], NEWEST[count:]), f"megorzes(három mentés, {count})")


def check_untouched(solution, stdout):
    """megorzes: a kapott lista nem változik"""
    rows = list(ROWS)
    solution.megorzes(rows, 1)
    assert rows == ROWS, "a kapott lista sorrendje megváltozott: a sorted új listát ad, a sort a meglévőt rendezi át"


def check_total(solution, stdout):
    """osszes_gb: üres listára 0"""
    _eq(solution.osszes_gb(ROWS), 1235, "osszes_gb(három mentés)")
    _eq(solution.osszes_gb([]), 0, "osszes_gb([])")
