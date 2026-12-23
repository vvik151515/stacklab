"""F1 gy-szivargas: szivárgó folyamatok, és mikor fogy el a memória."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


SAMPLES = {"adatbázis": [4000, 4100, 4050, 4080], "webapp": [800, 950, 1130, 1250], "ügynök": [60, 60, 60, 60]}


def check_leaks(solution, stdout):
    """szivargok: csak ami minden méréskor nőtt"""
    _eq(solution.szivargok(SAMPLES), {"webapp": 150}, "szivargok(a példa adatai)")


def check_rate(solution, stdout):
    """szivargok: a növekedés az eltelt órákra jut"""
    _eq(solution.szivargok({"a": [100, 110, 130]}), {"a": 15}, "szivargok({'a': [100, 110, 130]})")
    _eq(solution.szivargok({"a": [100, 110, 125]}), {"a": 12.5}, "szivargok({'a': [100, 110, 125]})")


def check_short(solution, stdout):
    """szivargok: legalább három mérés kell"""
    _eq(solution.szivargok({"a": [1, 2], "b": [5], "c": [1, 2, 3]}), {"c": 1}, "két vagy egy mérésnél nincs ítélet: az eredmény")


def check_flat_step(solution, stdout):
    """szivargok: egyenlő szomszédos mérés nem növekedés"""
    _eq(solution.szivargok({"a": [10, 20, 20, 30]}), {}, "szivargok({'a': [10, 20, 20, 30]})")


def check_hours(solution, stdout):
    """megtelik: egész óra, amikor először meghaladja"""
    _eq(solution.megtelik(SAMPLES, 8192), 19, "megtelik(a példa adatai, 8192)")
    _eq(solution.megtelik({"a": [100, 200, 300], "b": [50, 50, 50]}, 400), 1, "megtelik(350 foglalt, +100 óránként, 400)")


def check_exact(solution, stdout):
    """megtelik: a pontos betelés még nem meghaladás"""
    _eq(solution.megtelik({"a": [100, 200, 300]}, 500), 3, "megtelik(300 foglalt, +100 óránként, 500)")
    _eq(solution.megtelik({"a": [100, 200, 300]}, 300), 1, "megtelik(300 foglalt, +100 óránként, 300)")


def check_now(solution, stdout):
    """megtelik: ha már most több, 0"""
    _eq(solution.megtelik({"a": [100, 200, 300]}, 250), 0, "megtelik(300 foglalt, 250)")
    _eq(solution.megtelik({"a": [300, 300, 300]}, 250), 0, "megtelik(300 foglalt, nincs szivárgó, 250)")


def check_never(solution, stdout):
    """megtelik: szivárgó nélkül None"""
    _eq(solution.megtelik({"a": [300, 200, 300]}, 500), None, "megtelik(nincs szivárgó, 500)")


def check_untouched(solution, stdout):
    """a mérések nem változnak"""
    samples = {"a": [1, 2, 3], "b": [3, 2, 1]}
    solution.szivargok(samples)
    solution.megtelik(samples, 100)
    assert samples == {"a": [1, 2, 3], "b": [3, 2, 1]}, "a kapott mérések megváltoztak"
