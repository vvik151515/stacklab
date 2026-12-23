from datetime import date


def hatra(ma, lejarat):
    """Hány nap van még a lejáratig, vagy mióta járt le."""
    napok = (lejarat - ma).days
    if napok >= 0:
        return f"még {napok} nap"
    if napok == 0:
        return "ma jár le"
    return f"{-napok} napja lejárt"


print(hatra(date(2026, 2, 27), date(2026, 3, 11)))
