"""P7 pb-elgepelt: kötelező mező, elrejtett hiány nélkül."""


def check_counts(solution, stdout):
    """a szabad helyek száma"""
    for beds, taken, want in ((3, 2, 1), (4, 0, 4), (2, 2, 0)):
        got = solution.szabad_helyek({"szam": 7, "ferohely": beds, "foglalt": taken})
        assert got == want, f"{beds} ágyból {taken} foglalt: {want} szabad hely kellene, de {got!r} lett"


def check_missing(solution, stdout):
    """hiányzó mezőnél leáll, és megnevezi"""
    for missing in ("foglalt", "ferohely"):
        room = {"szam": 7, "ferohely": 3, "foglalt": 2}
        del room[missing]
        try:
            got = solution.szabad_helyek(room)
        except KeyError as error:
            assert missing in str(error), f"a hiba a hiányzó {missing!r} mezőt nevezze meg, ez jött: {error}"
        else:
            raise AssertionError(f"{missing!r} nélkül KeyError kellene, de az eredmény {got!r} lett")


def check_output(solution, stdout):
    """a program kimenete"""
    assert stdout.strip() == "Szabad: 1", f"'Szabad: 1' kellene, ez jött: {stdout.strip()!r}"
