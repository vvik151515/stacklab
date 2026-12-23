def jegy(pont):
    """0-49: 1, 50-64: 2, 65-79: 3, 80-89: 4, 90-100: 5; másra ValueError."""
    if not 0 <= pont <= 100:
        raise ValueError(f"0 és 100 közötti pont kell, ez jött: {pont}")
    for hatar, osztalyzat in [(90, 5), (80, 4), (65, 3), (50, 2)]:
        if pont >= hatar:
            return osztalyzat
    return 1


def szol(pont):
    """Igaz, ha a jegy erre a pontra ValueError kivételt ad."""
    try:
        jegy(pont)
    except ValueError:
        return True
    return False


assert jegy(0) == 1
assert jegy(49) == 1
assert jegy(50) == 2
assert jegy(100) == 5
assert jegy(80) == 4
assert szol(101)
