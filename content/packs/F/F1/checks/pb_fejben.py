"""F1 pb-fejben: becslés három számmal."""

# ruff: noqa: F821 - the check runner provides predicted


def check_disk(solution, stdout):
    """500 ugrás a merevlemezen"""
    predicted("merevlemez_s", 4, "500 · 8 ms, aztán ezredmásodpercből másodperc")


def check_memory(solution, stdout):
    """10 000 olvasás a memóriából"""
    predicted("memoria_ms", 1, "10 000 · 100 ns; egy ezredmásodperc egymillió nanoszekundum")


def check_ratio(solution, stdout):
    """hányszoros a különbség"""
    predicted("hanyszor", 80000, "mindkét idő legyen nanoszekundumban: 8 000 000 és 100")
