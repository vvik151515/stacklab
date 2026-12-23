"""I5a pb-fajta: rossz típus vagy rossz érték."""

# ruff: noqa: F821 - the check runner provides predicted


def check_value(solution, stdout):
    """jó típus, rossz érték"""
    predicted("a", "ValueError", "az int szövegből is tud számot készíteni, csak ebből nem")
    predicted("d", "ValueError", "az index bármilyen elemet kereshet, ez éppen nincs a listában")


def check_type(solution, stdout):
    """rossz típus"""
    predicted("b", "TypeError", "egyetlen számnak sincs hossza")
    predicted("c", "TypeError", "szöveghez semmilyen szám nem fűzhető")
    predicted("e", "TypeError", "az idézőjel miatt ez szöveg, és szöveget a round soha nem kerekít")
