"""F3 gy-levag: bájtban megadott korlát."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_fits(solution, stdout):
    """belefer: a kódolt hossz számít"""
    for text, room, want in (("Kiss Anna", 9, True), ("Őry Örs", 8, False), ("Őry Örs", 9, True), ("Szűcs Győző", 11, False), ("", 0, True), ("€", 2, False)):
        got = solution.belefer(text, room)
        assert bool(got) == want, f"belefer({text!r}, {room}) értéke {want} kellene, de {got!r} lett"


def check_cut(solution, stdout):
    """levag: nincs csonka karakter, és nem rövidebb a kelleténél"""
    for text, room, want in (
        ("Szűcs Győző", 9, "Szűcs Gy"),
        ("Szűcs Győző", 10, "Szűcs Gy"),
        ("Szűcs Győző", 11, "Szűcs Győ"),
        ("Őry Örs", 1, ""),
        ("Őry Örs", 2, "Ő"),
        ("ab€", 4, "ab"),
        ("ab€", 5, "ab€"),
        ("a😀", 4, "a"),
    ):
        _eq(solution.levag(text, room), want, f"levag({text!r}, {room})")


def check_whole(solution, stdout):
    """levag: ami elfér, változatlan"""
    for text in ("Kiss Anna", "Őry Örs", ""):
        _eq(solution.levag(text, 40), text, f"levag({text!r}, 40)")


def check_limit(solution, stdout):
    """levag: az eredmény mindig elfér"""
    text = "Tűzoltó Őrs € 😀"
    for room in range(30):
        size = len(solution.levag(text, room).encode("utf-8"))
        assert size <= room, f"levag({text!r}, {room}) eredménye {size} bájt, tehát nem fér el"
