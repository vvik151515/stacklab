"""P5 v-megtelik: a számítás és a megfogalmazás két függvény."""

import contextlib
import io


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_days(solution, stdout):
    """napok_megtelesig: a megkezdett nap is számít, az egész osztás nem ad többet"""
    for data, want in (((365, 500, 20), 7), ((400, 500, 20), 5), ((499, 500, 20), 1), ((0, 500, 500), 1), ((0, 500, 499), 2)):
        _eq(solution.napok_megtelesig(*data), want, f"napok_megtelesig{data}")


def check_full(solution, stdout):
    """a tele lemez 0, növekedés nélkül is"""
    for data in ((500, 500, 5), (500, 500, 0), (510, 500, 5)):
        _eq(solution.napok_megtelesig(*data), 0, f"napok_megtelesig{data}")


def check_not_growing(solution, stdout):
    """ha nem nő, None"""
    for data in ((120, 500, 0), (120, 500, -4)):
        _eq(solution.napok_megtelesig(*data), None, f"napok_megtelesig{data}")


def check_report(solution, stdout):
    """jelentes: a három mondat, a naponta elhagyható"""
    _eq(solution.jelentes("DB01", 365, 500, 20), "DB01: 7 nap múlva telik meg", 'jelentes("DB01", 365, 500, 20)')
    _eq(solution.jelentes("LOG01", 500, 500, naponta=5), "LOG01: megtelt", 'jelentes("LOG01", 500, 500, naponta=5)')
    _eq(solution.jelentes("WEB01", 120, 500), "WEB01: nem telik meg", 'jelentes("WEB01", 120, 500)')


def check_silent(solution, stdout):
    """a függvények nem írnak a képernyőre"""
    with contextlib.redirect_stdout(io.StringIO()) as out:
        solution.jelentes("DB01", 365, 500, 20)
    assert not out.getvalue(), "a jelentes adja vissza a sort, a kiírás a főprogram dolga"
