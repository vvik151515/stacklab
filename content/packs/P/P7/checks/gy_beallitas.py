"""P7 gy-beallitas: beállítások beolvasása, kiegészítése, ismeretlen kulcsok."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_read(solution, stdout):
    """beolvas: párok, szóközök nélkül"""
    text = "port=9000; naplozas = debug ;cel=x"
    _eq(solution.beolvas(text), {"port": "9000", "naplozas": "debug", "cel": "x"}, f"beolvas({text!r})")


def check_equals(solution, stdout):
    """beolvas: az értékben is lehet egyenlőségjel"""
    text = "cel=http://10.0.0.5/?q=1&r=2"
    _eq(solution.beolvas(text), {"cel": "http://10.0.0.5/?q=1&r=2"}, f"beolvas({text!r})")


def check_empty(solution, stdout):
    """beolvas: üres szövegre üres szótár"""
    _eq(solution.beolvas(""), {}, "beolvas('')")


def check_merge(solution, stdout):
    """kiegeszit: a saját érték győz, a hiányzó az alapból jön"""
    got = solution.kiegeszit({"port": "9000", "uj": "1"}, {"port": "8080", "naplozas": "info"})
    _eq(got, {"port": "9000", "naplozas": "info", "uj": "1"}, "kiegeszit({'port': '9000', 'uj': '1'}, {...})")


def check_untouched(solution, stdout):
    """kiegeszit: új szótárt ad, az eredetiek nem változnak"""
    own, base = {"port": "9000"}, {"port": "8080", "naplozas": "info"}
    got = solution.kiegeszit(own, base)
    assert base == {"port": "8080", "naplozas": "info"}, "az alapértékek megváltoztak: előbb másolat kell, dict(alap)"
    assert own == {"port": "9000"}, "a saját beállítások szótára megváltozott"
    assert got is not own and got is not base, "az eredmény új szótár legyen"


def check_unknown(solution, stdout):
    """ismeretlen: rendezve azok, amelyeket az alap nem ismer"""
    base = {"port": "8080", "naplozas": "info"}
    got = solution.ismeretlen({"zold": "1", "port": "1", "naplzas": "debug", "alma": "2"}, base)
    _eq(got, ["alma", "naplzas", "zold"], "ismeretlen({'zold', 'port', 'naplzas', 'alma'}, {'port', 'naplozas'})")
    _eq(solution.ismeretlen({"port": "1"}, base), [], "ismeretlen({'port': '1'}, ...)")
