"""P6 gy-aktivak: törlés bejárás közben, és közös lista a hívóval."""


def check_neighbours(solution, stdout):
    """két szomszédos karbantartott szerver is kimarad"""
    got = solution.aktivak(["web01", "web02", "db01", "mail01"], ["web01", "web02"])
    want = ["db01", "mail01"]
    assert got == want, f"{want} kellene, de {got!r} lett: mi történik a ciklusban egy törlés után?"


def check_cases(solution, stdout):
    """más listákkal is jó, a sorrend megmarad"""
    for servers, down, want in (
        (["a", "b", "c"], [], ["a", "b", "c"]),
        (["a", "b", "c"], ["a", "b", "c"], []),
        (["d", "b", "c", "a"], ["b"], ["d", "c", "a"]),
        ([], ["a"], []),
        (["a"], ["x"], ["a"]),
    ):
        got = solution.aktivak(list(servers), list(down))
        assert got == want, f"az aktivak({servers}, {down}) értéke {want} kellene, de {got!r} lett"


def check_untouched(solution, stdout):
    """a hívó listái nem változnak"""
    servers, down = ["web01", "db01", "web02"], ["web01", "web02"]
    solution.aktivak(servers, down)
    assert servers == ["web01", "db01", "web02"], f"a függvény a hívó listáját is módosította: {servers}"
    assert down == ["web01", "web02"], f"a karbantartas lista is megváltozott: {down}"


def check_output(solution, stdout):
    """a program kimenete: két aktív, négy összes"""
    want = ["Aktív: ['db01', 'mail01']", "Összes szerver: 4"]
    got = [line.strip() for line in stdout.splitlines() if line.strip()]
    assert got == want, f"a kimenet ez kellene: {want}, de ez lett: {got}"
