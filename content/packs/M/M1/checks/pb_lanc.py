"""M1 pb-lanc: a leggyakoribb folytatások lánca, két megállási okkal."""

MODELL = {"és": {"az": 3, "egy": 1}, "az": {"és": 2, "ember": 1}, "egy": {"nap": 1, "este": 1, "perc": 4}}


def _eq(solution, kezdo, hossz, want):
    got = solution.lanc(MODELL, kezdo, hossz)
    assert got == want, f"lanc(modell, {kezdo!r}, {hossz}) értéke {want} kellene, de {got} lett; a modell: {MODELL}"


def check_limit(solution, stdout):
    """a kör a hosszkorlátnál áll meg"""
    _eq(solution, "és", 5, ["és", "az", "és", "az", "és"])
    _eq(solution, "az", 2, ["az", "és"])


def check_dead_end(solution, stdout):
    """folytatás nélkül megáll"""
    _eq(solution, "egy", 9, ["egy", "perc"])
    _eq(solution, "nap", 9, ["nap"])


def check_shortest(solution, stdout):
    """egy hosszú lánc csak a kezdő szó"""
    _eq(solution, "és", 1, ["és"])


def check_tie(solution, stdout):
    """egyenlőségnél az első nyer"""
    got = solution.lanc({"a": {"kutya": 2, "macska": 2}}, "a", 3)
    assert got == ["a", "kutya"], f"egyenlő darabszámnál az elsőként látott kell: ['a', 'kutya'], de {got} lett"
