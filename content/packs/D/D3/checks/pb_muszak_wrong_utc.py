from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def vilagido(helyi):
    """A budapesti óra szerinti időpont világidőben."""
    return helyi.replace(tzinfo=timezone.utc).astimezone(timezone.utc)


def orak(jott, ment):
    """A ténylegesen eltelt órák száma."""
    return (vilagido(ment) - vilagido(jott)).total_seconds() / 3600


print(orak(datetime(2026, 3, 14, 22, 0), datetime(2026, 3, 15, 6, 0)))
print(orak(datetime(2026, 3, 28, 22, 0), datetime(2026, 3, 29, 6, 0)))
print(orak(datetime(2026, 10, 24, 22, 0), datetime(2026, 10, 25, 6, 0)))
