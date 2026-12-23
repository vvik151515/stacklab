"""F3 pb-bom: fejléc BOM-mal és anélkül."""


def _is(solution, data, name, want):
    got = solution.van_oszlop(data, name)
    assert bool(got) == want, f"van_oszlop({data!r}, {name!r}): a várt válasz {want}, de {got!r} lett"


def check_with_bom(solution, stdout):
    """táblázatkezelőből mentett fájl"""
    data = "név;kor;város".encode("utf-8-sig")
    for name in ("név", "kor", "város"):
        _is(solution, data, name, True)


def check_without(solution, stdout):
    """BOM nélküli fájl"""
    _is(solution, "név;kor".encode(), "név", True)
    _is(solution, "név;kor".encode(), "kor", True)


def check_missing(solution, stdout):
    """nem létező oszlop"""
    for data in ("név;kor".encode(), "név;kor".encode("utf-8-sig")):
        _is(solution, data, "né", False)
        _is(solution, data, "cím", False)
