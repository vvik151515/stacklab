"""P8 gy-osszefuz: napi naplók egy fájlba, időrendben."""

import pathlib

# ruff: noqa: F821 - the check runner provides with_files


def _text(after, name):
    """A fájl tartalma a futás után; a sorvége jel fajtája nem számít."""
    assert name in after, f"nem készült el ez a fájl: {name}; ezek vannak: {sorted(after)}"
    return after[name].replace("\r\n", "\n")


def _elsewhere(given):
    """Ugyanaz egy olyan gépen, amelyik fordított sorrendben sorolja fel a mappát."""
    real = pathlib.Path.glob, pathlib.Path.iterdir
    pathlib.Path.glob = lambda self, *a, **k: iter(sorted(real[0](self, *a, **k), reverse=True))
    pathlib.Path.iterdir = lambda self: iter(sorted(real[1](self), reverse=True))
    try:
        return with_files(given)
    finally:
        pathlib.Path.glob, pathlib.Path.iterdir = real


GIVEN = {
    "naplok/2027-05-02.log": "08:00 INFO b\n",
    "naplok/2027-05-01.log": "07:00 INFO a\n07:30 HIBA két szó\n",
    "naplok/2027-05-03.log": "09:00 INFO c",
    "naplok/jegyzet.txt": "nem napló\n",
    "osszes.log": "régi tartalom\n",
}
WANT = [
    "2027-05-01 07:00 INFO a",
    "2027-05-01 07:30 HIBA két szó",
    "2027-05-02 08:00 INFO b",
    "2027-05-03 09:00 INFO c",
]


def _rows(result):
    return _text(result[1], "osszes.log").splitlines()


def check_all(solution, stdout):
    """minden nap benne van, és semmi más"""
    got = _rows(with_files(GIVEN))
    missing = [row for row in WANT if row not in got]
    assert not missing, f"ezek hiányoznak az osszes.log fájlból: {missing}"
    assert "2027-05-01 " not in got and "" not in got, f"üres sorok vannak a naplósorok között: {got}"
    assert not [row for row in got if "napló" in row], f"nem naplófájl tartalma is bekerült: {got}"
    assert "régi tartalom" not in got, "a korábbi futás eredménye is benne maradt; a második futás így duplázna"


def check_order(solution, stdout):
    """időrendben, bármilyen sorrendben adja a gép a fájlokat"""
    for result in (with_files(GIVEN), _elsewhere(GIVEN)):
        got = _rows(result)
        assert got == WANT, f"a mappa sorrendje gépenként más lehet; ezt kaptam: {got}"


def check_sources(solution, stdout):
    """a napi naplók nem változnak"""
    _, after = with_files(GIVEN)
    changed = [name for name in GIVEN if name.startswith("naplok/") and after.get(name) != GIVEN[name]]
    assert not changed, f"ezek megváltoztak: {changed}"
