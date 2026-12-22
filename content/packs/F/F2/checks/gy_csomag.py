"""F2 gy-csomag: három adat két bájtban, és vissza."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"

CASES = ((-5, 40, True, 64337), (21, 45, False, 5466), (0, 0, False, 0), (127, 100, True, 32713), (-128, 0, False, 32768), (-1, 100, True, 65481), (0, 0, True, 1))


def check_pack(solution, stdout):
    """csomagol: a leírás szerinti 16 bit"""
    for temperature, humidity, alarm, want in CASES:
        _eq(solution.csomagol(temperature, humidity, alarm), want, f"csomagol({temperature}, {humidity}, {alarm})")


def check_unpack(solution, stdout):
    """kibont: mindhárom adat, előjellel"""
    for temperature, humidity, alarm, packed in CASES:
        got = solution.kibont(packed)
        _eq(tuple(got), (temperature, humidity, alarm), f"kibont({packed})")


def check_bool(solution, stdout):
    """kibont: a riasztás True vagy False"""
    for packed in (0, 1):
        alarm = solution.kibont(packed)[2]
        assert isinstance(alarm, bool), f"kibont({packed}) harmadik eleme True vagy False legyen, de {alarm!r} lett"


def check_round_trip(solution, stdout):
    """oda-vissza minden hőmérsékletre"""
    for temperature in range(-128, 128):
        packed = solution.csomagol(temperature, 55, False)
        assert 0 <= packed <= 65535, f"csomagol({temperature}, 55, False) nem fér el két bájtban: {packed}"
        _eq(tuple(solution.kibont(packed)), (temperature, 55, False), f"kibont(csomagol({temperature}, 55, False))")
