"""P1 pb-gib: ugyanaz a lemez GiB-ban."""

# ruff: noqa: F821 - the check runner provides numbers, run_with and shows


def check_size(solution, stdout):
    """a méret 931.5 GiB"""
    assert "1000.2" not in numbers(stdout), "ez még a GB-ban számolt méret: a kettes alapú egységhez 1024 kell"
    shows(stdout, "931.5", "a lemez mérete", ("GiB",))


def check_other_size(solution, stdout):
    """másik lemezzel is jó: 536870912000 bájt = 500.0 GiB"""
    _, out = run_with({"bajt": 536870912000})
    shows(out, "500.0", "536870912000 bájtnál a lemez mérete", ("GiB",))
