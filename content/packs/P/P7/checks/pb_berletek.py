"""P7 pb-berletek: törlés a kapott szótárból, bejárás közbeni hiba nélkül."""


def check_sample(solution, stdout):
    """a példa: aki ma jár le, még marad"""
    passes = {"Anna": 120, "Béla": 45, "Csilla": 88, "Dóra": 30}
    solution.takarit(passes, 88)
    assert passes == {"Anna": 120, "Csilla": 88}, (
        f"a 88. napon Anna (120) és Csilla (88) bérlete él, a szótár viszont: {passes}"
    )


def check_all_expired(solution, stdout):
    """mind lejárt, egymás után"""
    passes = {"a": 1, "b": 2, "c": 3}
    solution.takarit(passes, 200)
    assert passes == {}, f"mindegyik lejárt, üres szótár kellene, de ez maradt: {passes}"


def check_none_expired(solution, stdout):
    """egyik sem járt le"""
    passes = {"a": 100, "b": 200}
    solution.takarit(passes, 5)
    assert passes == {"a": 100, "b": 200}, f"egyik sem járt le, de ez maradt: {passes}"
