from datetime import datetime, timedelta, timezone


def rendeles_ideje(ezred):
    t = datetime.fromtimestamp(ezred / 1000, tz=timezone.utc) + timedelta(hours=1)
    return t.strftime("%Y.%m.%d. %H:%M")
