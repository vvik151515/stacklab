from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def rendeles_ideje(ezred):
    """Ezredmásodperces időbélyegből a budapesti idő, szövegként."""
    t = datetime.fromtimestamp(ezred / 1000, tz=timezone.utc)
    return t.astimezone(ZoneInfo("Europe/Budapest")).strftime("%Y.%m.%d. %H:%m")


print(rendeles_ideje(1774737600000))
