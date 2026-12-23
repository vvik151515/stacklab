"""F2 gy-kupon: hat jegyű kuponkód összetéveszthető jelek nélkül."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


PAIRS = (
    (0, "222-222"),
    (1, "222-223"),
    (31, "222-22Z"),
    (32, "222-232"),
    (1000, "222-2ZA"),
    (32**3, "223-222"),
    (32**6 - 1, "ZZZ-ZZZ"),
)


def check_code(solution, stdout):
    """kod: az új jegyekkel, középen kötőjellel"""
    for number, text in PAIRS:
        _eq(solution.kod(number), text, f"kod({number})")


def check_number(solution, stdout):
    """sorszam: kötőjellel és anélkül"""
    for number, text in PAIRS:
        _eq(solution.sorszam(text), number, f"sorszam({text!r})")
        plain = text.replace("-", "")
        _eq(solution.sorszam(plain), number, f"sorszam({plain!r})")


def check_case(solution, stdout):
    """sorszam: a kisbetű is jó"""
    _eq(solution.sorszam("222-2za"), 1000, "sorszam('222-2za')")


def check_invalid(solution, stdout):
    """sorszam: rossz hossz vagy tiltott jel esetén None"""
    for text in ("", "222-22", "222-2222", "222-22O", "222-220", "I22-222", "122-222", "222 222"):
        _eq(solution.sorszam(text), None, f"sorszam({text!r})")
